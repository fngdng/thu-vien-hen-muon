from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_GET, require_POST

from .apps import FoldSearch, fold_search
from .models import Book, Loan, Topic
from .services import LoanError, change_loan, reserve_book


def _search(request):
    return request.GET.get("q", "").strip()[:120]


def _loans():
    return Loan.objects.select_related("reader", "copy__book__topic")


@require_GET
def catalog(request):
    query = _search(request)
    topic = request.GET.get("topic", "")[:50]
    books = Book.objects.with_stock()
    if query:
        key = fold_search(query)
        books = books.alias(
            search_title=FoldSearch("title"),
            search_author=FoldSearch("author"),
            search_topic=FoldSearch("topic__name"),
        ).filter(
            Q(search_title__contains=key) | Q(search_author__contains=key) | Q(search_topic__contains=key)
        )
    if topic:
        books = books.filter(topic__slug=topic)
    page = Paginator(books, 12).get_page(request.GET.get("page"))
    return render(
        request,
        "circulation/catalog.html",
        {"page": page, "query": query, "topic": topic, "topics": Topic.objects.all()},
    )


@require_GET
def book_detail(request, slug):
    book = get_object_or_404(Book.objects.with_stock(), slug=slug)
    current = None
    if request.user.is_authenticated and not request.user.is_staff:
        current = _loans().filter(reader=request.user, copy__book=book, status__in=Loan.ACTIVE).first()
    return render(request, "circulation/book_detail.html", {"book": book, "current": current})


@require_POST
@login_required
def reserve(request, slug):
    if request.user.is_staff:
        raise PermissionDenied
    book = get_object_or_404(Book, slug=slug)
    try:
        loan = reserve_book(request.user, book)
    except LoanError as error:
        messages.error(request, str(error))
        return redirect("book_detail", slug=slug)
    messages.success(request, "Đã giữ sách. Đưa mã xác nhận cho thủ thư tại quầy.")
    return redirect("loan_detail", public_id=loan.public_id)


@require_GET
@login_required
def reader_loans(request):
    if request.user.is_staff:
        return redirect("desk")
    loans = _loans().filter(reader=request.user)
    page = Paginator(loans, 12).get_page(request.GET.get("page"))
    return render(request, "circulation/reader_loans.html", {"page": page})


@require_GET
@login_required
def loan_detail(request, public_id):
    loan = get_object_or_404(_loans(), public_id=public_id, reader=request.user)
    return render(request, "circulation/loan_detail.html", {"loan": loan})


@require_POST
@login_required
def cancel_reservation(request, public_id):
    loan = get_object_or_404(Loan, public_id=public_id, reader=request.user)
    return _update(request, loan, "cancel", "loan_detail", public_id=public_id)


@require_GET
@login_required
def desk(request):
    if not request.user.is_staff:
        raise PermissionDenied
    query = _search(request)
    status = request.GET.get("status", "active")
    loans = _loans()
    if status == "active":
        loans = loans.filter(status__in=Loan.ACTIVE)
    elif status in Loan.Status.values:
        loans = loans.filter(status=status)
    else:
        status = "all"
    if query:
        key = fold_search(query)
        match = Q(reader__username__icontains=query) | Q(search_title__contains=key) | Q(search_name__contains=key)
        code = query.replace("-", "")
        if code and all(character in "0123456789abcdef" for character in code.lower()):
            match |= Q(public_id__istartswith=code)
        loans = loans.alias(
            search_title=FoldSearch("copy__book__title"),
            search_name=FoldSearch("reader__first_name"),
        ).filter(match)
    page = Paginator(loans, 12).get_page(request.GET.get("page"))
    return render(
        request,
        "circulation/desk.html",
        {"page": page, "query": query, "status": status, "statuses": Loan.Status.choices},
    )


@require_POST
@login_required
def desk_action(request, public_id, action):
    if not request.user.is_staff:
        raise PermissionDenied
    loan = get_object_or_404(Loan, public_id=public_id)
    return _update(request, loan, action, "desk")


def _update(request, loan, action, destination, **kwargs):
    try:
        message = change_loan(loan.pk, action)
    except LoanError as error:
        messages.error(request, str(error))
    else:
        messages.success(request, message)
    return redirect(destination, **kwargs)

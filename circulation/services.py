from datetime import timedelta

from django.db import transaction
from django.utils import timezone

from .models import Copy, Loan


class LoanError(Exception):
    """A rejected circulation operation that can be explained to the user."""


@transaction.atomic
def reserve_book(reader, book):
    if Loan.objects.filter(reader=reader, copy__book=book, status__in=Loan.ACTIVE).exists():
        raise LoanError("Bạn đã có lượt giữ hoặc mượn đang mở cho sách này.")

    copy = (
        Copy.objects.filter(book=book, circulating=True)
        .exclude(loans__status__in=Loan.ACTIVE)
        .first()
    )
    if copy is None:
        raise LoanError("Sách hiện hết bản khả dụng. Vui lòng chọn đầu sách khác.")

    return Loan.objects.create(reader=reader, copy=copy)


@transaction.atomic
def change_loan(loan_id, action):
    loan = Loan.objects.get(pk=loan_id)
    now = timezone.now()
    if action == "handover" and loan.status == Loan.Status.RESERVED:
        loan.status = Loan.Status.BORROWED
        loan.borrowed_at = now
        loan.due_date = timezone.localdate(now) + timedelta(days=14)
        loan.save(update_fields=["status", "borrowed_at", "due_date"])
        return "Đã xác nhận giao sách."
    if action == "return" and loan.status == Loan.Status.BORROWED:
        loan.status = Loan.Status.RETURNED
        loan.closed_at = now
        loan.save(update_fields=["status", "closed_at"])
        return "Đã xác nhận nhận trả sách."
    if action == "cancel" and loan.status == Loan.Status.RESERVED:
        loan.status = Loan.Status.CANCELLED
        loan.closed_at = now
        loan.save(update_fields=["status", "closed_at"])
        return "Đã hủy lượt giữ và giải phóng bản sách."

    raise LoanError("Thao tác không phù hợp với trạng thái hiện tại của lượt.")

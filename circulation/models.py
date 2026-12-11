import uuid

from django.conf import settings
from django.db import models
from django.db.models import Count, Q
from django.utils import timezone


class Topic(models.Model):
    name = models.CharField("tên", max_length=80, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name


class BookQuerySet(models.QuerySet):
    def with_stock(self):
        circulation = Q(copies__circulating=True)
        return self.annotate(
            stock=Count("copies", filter=circulation, distinct=True),
            available=Count("copies", filter=circulation, distinct=True)
            - Count(
                "copies",
                filter=circulation & Q(copies__loans__status__in=Loan.ACTIVE),
                distinct=True,
            ),
        ).select_related("topic").order_by("title", "pk")


class Book(models.Model):
    class Cover(models.TextChoices):
        BLUE = "blue", "Xanh lam"
        GREEN = "green", "Xanh lá"
        ORANGE = "orange", "Cam"
        LILAC = "lilac", "Tím nhạt"

    title = models.CharField("tên sách", max_length=180)
    slug = models.SlugField(max_length=180, unique=True)
    author = models.CharField("tác giả", max_length=120)
    summary = models.TextField("giới thiệu")
    topic = models.ForeignKey(Topic, on_delete=models.PROTECT, related_name="books")
    cover = models.CharField(max_length=8, choices=Cover.choices, default=Cover.BLUE)

    objects = BookQuerySet.as_manager()

    class Meta:
        ordering = ["title", "pk"]

    def __str__(self):
        return self.title


class Copy(models.Model):
    book = models.ForeignKey(Book, on_delete=models.PROTECT, related_name="copies")
    barcode = models.CharField("mã bản", max_length=30, unique=True)
    circulating = models.BooleanField("đang lưu hành", default=True)

    class Meta:
        ordering = ["barcode"]

    def __str__(self):
        return f"{self.book} ({self.barcode})"


class Loan(models.Model):
    class Status(models.TextChoices):
        RESERVED = "reserved", "Đang giữ"
        BORROWED = "borrowed", "Đang mượn"
        RETURNED = "returned", "Đã trả"
        CANCELLED = "cancelled", "Đã hủy"

    ACTIVE = (Status.RESERVED, Status.BORROWED)

    reader = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="library_loans"
    )
    copy = models.ForeignKey(Copy, on_delete=models.PROTECT, related_name="loans")
    public_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.RESERVED)
    reserved_at = models.DateTimeField(default=timezone.now)
    borrowed_at = models.DateTimeField(null=True, blank=True)
    due_date = models.DateField(null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ["-reserved_at", "-pk"]
        constraints = [
            models.UniqueConstraint(
                fields=["copy"],
                condition=Q(status__in=["reserved", "borrowed"]),
                name="single_active_loan_per_copy",
            ),
            models.CheckConstraint(
                condition=(
                    Q(status="reserved", borrowed_at__isnull=True, due_date__isnull=True, closed_at__isnull=True)
                    | Q(status="borrowed", borrowed_at__isnull=False, due_date__isnull=False, closed_at__isnull=True)
                    | Q(status="returned", borrowed_at__isnull=False, due_date__isnull=False, closed_at__isnull=False)
                    | Q(status="cancelled", borrowed_at__isnull=True, due_date__isnull=True, closed_at__isnull=False)
                ),
                name="loan_status_matches_timestamps",
            ),
        ]

    @property
    def code(self):
        return self.public_id.hex[:12].upper()

    @property
    def overdue(self):
        return self.status == self.Status.BORROWED and self.due_date < timezone.localdate()

    def __str__(self):
        return f"{self.code} · {self.get_status_display()}"

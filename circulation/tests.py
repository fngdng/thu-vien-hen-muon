from concurrent.futures import ThreadPoolExecutor
from datetime import timedelta
from io import StringIO
from threading import Barrier

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import IntegrityError, connections, transaction
from django.test import Client, TestCase, TransactionTestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Book, Copy, Loan, Topic
from .services import LoanError, reserve_book


def make_book():
    topic = Topic.objects.create(name="Thiết kế", slug="thiet-ke")
    book = Book.objects.create(
        topic=topic, title="Bản đồ trải nghiệm", slug="ban-do", author="Mai Dương", summary="Tóm tắt."
    )
    copy = Copy.objects.create(book=book, barcode="TEST-01")
    return book, copy


class CirculationTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.book, cls.copy = make_book()
        users = get_user_model().objects
        cls.reader = users.create_user(username="reader")
        cls.other = users.create_user(username="other")
        cls.staff = users.create_user(username="desk", is_staff=True)

    def setUp(self):
        self.detail = reverse("book_detail", args=[self.book.slug])
        self.reserve = reverse("reserve", args=[self.book.slug])

    def stock(self):
        return Book.objects.with_stock().get(pk=self.book.pk).available

    def post_staff_action(self, loan, action):
        return self.client.post(reverse("desk_action", args=[loan.public_id, action]), follow=True)

    def test_catalog_search_by_title_author_and_topic(self):
        for params in (
            {"q": "BẢN ĐỒ"}, {"q": "mai duong"}, {"q": "thiết kế"}, {"topic": "thiet-ke"},
        ):
            with self.subTest(params=params):
                self.assertContains(self.client.get(reverse("catalog"), params), self.book.title)
        self.assertNotContains(self.client.get(reverse("catalog"), {"q": "python"}), self.book.title)
        self.assertContains(self.client.get(self.detail), "Còn 1/1 bản")

    def test_noncirculating_copy_does_not_count_or_get_reserved(self):
        self.copy.circulating = False
        self.copy.save()
        self.assertEqual(self.stock(), 0)
        with self.assertRaises(LoanError):
            reserve_book(self.reader, self.book)

    def test_catalog_pagination_keeps_filters_and_stable_boundaries(self):
        Book.objects.bulk_create(
            [
                Book(topic=self.book.topic, title=f"Sách {number:02}", slug=f"sach-{number}", author="Tác giả")
                for number in range(13)
            ]
        )
        params = {"q": "sach", "topic": self.book.topic.slug}
        first = self.client.get(reverse("catalog"), params)
        self.assertContains(first, "?q=sach&amp;topic=thiet-ke&amp;page=2")
        self.assertContains(first, "Sách 11")
        self.assertNotContains(first, "Sách 12")
        last = self.client.get(reverse("catalog"), {**params, "page": 2})
        self.assertContains(last, "Sách 12")
        self.assertNotContains(last, "Sách 11")

    def test_reader_receipt_reload_and_full_handover_return(self):
        self.client.force_login(self.reader)
        receipt = self.client.post(self.reserve, follow=True)
        loan = Loan.objects.get()
        self.assertContains(receipt, loan.code)
        self.assertContains(self.client.get(receipt.redirect_chain[-1][0]), loan.code)
        self.assertEqual(self.stock(), 0)

        self.client.force_login(self.staff)
        search = self.client.get(reverse("desk"), {"q": loan.code})
        self.assertContains(search, loan.code)
        self.assertContains(self.post_staff_action(loan, "handover"), "Đã xác nhận giao sách")
        loan.refresh_from_db()
        self.assertEqual(loan.status, Loan.Status.BORROWED)
        self.assertEqual(loan.due_date, timezone.localdate() + timedelta(days=14))
        self.assertEqual(self.stock(), 0)
        self.assertContains(self.post_staff_action(loan, "return"), "Đã xác nhận nhận trả sách")
        loan.refresh_from_db()
        self.assertEqual(loan.status, Loan.Status.RETURNED)
        self.assertIsNotNone(loan.closed_at)
        self.assertEqual(self.stock(), 1)

        self.client.force_login(self.reader)
        self.assertContains(self.client.get(reverse("reader_loans")), "Đã trả")

    def test_repeated_reserve_and_exhausted_stock(self):
        self.client.force_login(self.reader)
        self.client.post(self.reserve)
        repeat = self.client.post(self.reserve, follow=True)
        self.assertContains(repeat, "Bạn đã có lượt giữ hoặc mượn")
        self.client.force_login(self.other)
        exhausted = self.client.post(self.reserve, follow=True)
        self.assertContains(exhausted, "Sách hiện hết bản khả dụng")
        self.assertEqual(Loan.objects.count(), 1)

    def test_cancel_own_reservation_releases_copy(self):
        loan = reserve_book(self.reader, self.book)
        self.client.force_login(self.reader)
        cancel = reverse("cancel_reservation", args=[loan.public_id])
        self.assertContains(self.client.post(cancel, follow=True), "Đã hủy lượt giữ")
        self.assertContains(self.client.post(cancel, follow=True), "Thao tác không phù hợp")
        loan.refresh_from_db()
        self.assertEqual(loan.status, Loan.Status.CANCELLED)
        self.assertEqual(self.stock(), 1)

    def test_reader_cannot_access_other_loans_or_desk(self):
        loan = reserve_book(self.reader, self.book)
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse("loan_detail", args=[loan.public_id])).status_code, 404)
        self.assertEqual(self.client.post(reverse("cancel_reservation", args=[loan.public_id])).status_code, 404)
        self.assertEqual(self.client.get(reverse("desk")).status_code, 403)
        self.assertEqual(self.post_staff_action(loan, "handover").status_code, 403)
        loan.refresh_from_db()
        self.assertEqual(loan.status, Loan.Status.RESERVED)

    def test_staff_cannot_reserve_and_wrong_transition_keeps_state(self):
        loan = reserve_book(self.reader, self.book)
        self.client.force_login(self.staff)
        self.assertEqual(self.client.post(self.reserve).status_code, 403)
        self.assertContains(self.post_staff_action(loan, "return"), "Thao tác không phù hợp")
        loan.refresh_from_db()
        self.assertEqual(loan.status, Loan.Status.RESERVED)

    def test_mutation_requires_post_login_and_csrf(self):
        self.assertEqual(self.client.get(self.reserve).status_code, 405)
        self.assertRedirects(self.client.post(self.reserve), f"{reverse('login')}?next={self.reserve}")
        browser = Client(enforce_csrf_checks=True)
        browser.force_login(self.reader)
        self.assertEqual(browser.post(self.reserve).status_code, 403)
        self.assertFalse(Loan.objects.exists())

    def test_database_rejects_second_active_loan(self):
        reserve_book(self.reader, self.book)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Loan.objects.create(reader=self.other, copy=self.copy)

    def test_overdue_status_for_borrowed_copy(self):
        loan = reserve_book(self.reader, self.book)
        self.client.force_login(self.staff)
        self.post_staff_action(loan, "handover")
        Loan.objects.filter(pk=loan.pk).update(due_date=timezone.localdate() - timedelta(days=1))
        self.assertContains(self.client.get(reverse("desk")), "Quá hạn")

    def test_admin_can_add_catalog_entries(self):
        admin = get_user_model().objects.create_superuser(username="admin")
        self.client.force_login(admin)
        added = self.client.post(
            reverse("admin:circulation_book_add"),
            {
                "title": "Sách mới", "slug": "sach-moi", "author": "Hà An",
                "summary": "Giới thiệu.", "topic": self.book.topic_id, "cover": "blue",
            },
        )
        self.assertEqual(added.status_code, 302)
        book = Book.objects.get(slug="sach-moi")
        added_copy = self.client.post(
            reverse("admin:circulation_copy_add"),
            {"book": book.pk, "barcode": "NEW-01", "circulating": "on"},
        )
        self.assertEqual(added_copy.status_code, 302)
        self.assertContains(self.client.get(reverse("catalog")), book.title)
        self.assertContains(self.client.get(reverse("book_detail", args=[book.slug])), "Còn 1/1 bản")

    @override_settings(DEMO_MODE=True)
    def test_demo_seed_can_run_twice_without_duplicates(self):
        for _ in range(2):
            call_command("seed_demo", stdout=StringIO())
        self.assertEqual(Book.objects.count(), 7)
        self.assertEqual(Copy.objects.count(), 11)
        self.assertEqual(get_user_model().objects.filter(username="thuthu", is_staff=True).count(), 1)


class ConcurrentReservationTests(TransactionTestCase):
    def test_two_readers_compete_for_last_copy(self):
        book, _ = make_book()
        readers = [get_user_model().objects.create_user(username=name) for name in ("first", "second")]
        start = Barrier(2)

        def try_to_reserve(reader):
            try:
                start.wait(timeout=5)
                reserve_book(reader, book)
                return "reserved"
            except LoanError:
                return "unavailable"
            finally:
                connections.close_all()

        with ThreadPoolExecutor(max_workers=2) as pool:
            futures = [pool.submit(try_to_reserve, reader) for reader in readers]
            results = [future.result(timeout=15) for future in futures]
        self.assertCountEqual(results, ["reserved", "unavailable"])
        self.assertEqual(Loan.objects.count(), 1)
        self.assertEqual(Book.objects.with_stock().get(pk=book.pk).available, 0)

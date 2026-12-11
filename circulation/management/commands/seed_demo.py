import os
from secrets import token_urlsafe

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from circulation.models import Book, Copy, Topic


CATALOG = [
    ("cong-nghe", "Công nghệ", "du-lieu-quanh-ta", "Dữ liệu quanh ta", "An Minh",
     "Nhập môn cách thu thập, kiểm tra và kể chuyện từ dữ liệu nhỏ trong lớp học.", "blue", 2),
    ("cong-nghe", "Công nghệ", "thiet-ke-web-tung-buoc", "Thiết kế web từng bước", "Lam Hà",
     "Từ phác thảo màn hình đến biểu mẫu dễ dùng, với bài tập dành cho người mới.", "green", 1),
    ("thiet-ke", "Thiết kế", "ban-do-trai-nghiem", "Bản đồ trải nghiệm", "Mai Dương",
     "Cách quan sát một tác vụ và diễn đạt trở ngại của người dùng bằng bản đồ hành trình.", "orange", 2),
    ("thiet-ke", "Thiết kế", "chu-va-khoang-trang", "Chữ và khoảng trắng", "Tú Anh",
     "Bài đọc về bố cục, kiểu chữ và thiết kế tài liệu dễ đọc trên nhiều kích thước màn hình.", "lilac", 1),
    ("ky-nang", "Kỹ năng", "tu-hoc-cung-nhau", "Tự học cùng nhau", "Hòa Linh",
     "Những cách tổ chức buổi học ngắn, ghi mục tiêu và lấy phản hồi sau mỗi tuần.", "green", 2),
    ("ky-nang", "Kỹ năng", "ghi-chep-qua-du-an", "Ghi chép qua dự án", "Vân Chi",
     "Thực hành lưu kế hoạch, ghi quyết định và diễn giải một thay đổi bằng bằng chứng.", "blue", 2),
]

ACCOUNTS = [
    ("sinhvien", "Sinh viên thử 1", False, False),
    ("sinhvien2", "Sinh viên thử 2", False, False),
    ("thuthu", "Thủ thư thử", True, False),
    ("quantri", "Quản trị thử", True, True),
]


class Command(BaseCommand):
    help = "Create fictional books and local demo accounts."

    def add_arguments(self, parser):
        parser.add_argument("--reset-passwords", action="store_true")

    def handle(self, *args, **options):
        if not settings.DEMO_MODE:
            raise CommandError("Chỉ tạo dữ liệu mẫu với LIBRARY_DEMO=1.")

        credentials = []
        demo_password = os.environ.get("LIBRARY_DEMO_PASSWORD")
        with transaction.atomic():
            for sequence, entry in enumerate(CATALOG, start=1):
                topic_slug, topic_name, slug, title, author, summary, cover, count = entry
                topic, _ = Topic.objects.get_or_create(slug=topic_slug, defaults={"name": topic_name})
                book, _ = Book.objects.get_or_create(
                    slug=slug,
                    defaults={
                        "title": title, "author": author, "summary": summary, "cover": cover, "topic": topic,
                    },
                )
                for number in range(1, count + 1):
                    Copy.objects.get_or_create(
                        barcode=f"HM-{sequence:02}-{number:02}", defaults={"book": book}
                    )

            for username, name, staff, admin in ACCOUNTS:
                user, created = get_user_model().objects.get_or_create(
                    username=username,
                    defaults={"first_name": name, "is_staff": staff, "is_superuser": admin},
                )
                if created or options["reset_passwords"]:
                    password = demo_password or token_urlsafe(14)
                    user.set_password(password)
                    user.save(update_fields=["password"])
                    credentials.append((username, password))

        self.stdout.write(self.style.SUCCESS("Dữ liệu demo sẵn sàng."))
        if demo_password and credentials:
            self.stdout.write("Đã áp dụng LIBRARY_DEMO_PASSWORD cho các tài khoản được tạo hoặc đặt lại.")
        elif credentials:
            self.stdout.write("Mật khẩu cục bộ vừa tạo (giữ ở máy trình diễn):")
            for username, password in credentials:
                self.stdout.write(f"  {username}  {password}")
        else:
            self.stdout.write("Tài khoản đã tồn tại. Dùng --reset-passwords nếu cần đổi mật khẩu.")

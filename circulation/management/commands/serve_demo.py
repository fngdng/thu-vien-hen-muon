from django.conf import settings
from django.contrib.staticfiles.handlers import StaticFilesHandler
from django.core.management.base import BaseCommand, CommandError
from waitress import serve

from henmuon.wsgi import application


class Command(BaseCommand):
    help = "Serve the demo on loopback with Waitress and local static files."

    def add_arguments(self, parser):
        parser.add_argument("--port", default=8000, type=int)

    def handle(self, *args, **options):
        if not settings.DEMO_MODE:
            raise CommandError("Chỉ chạy máy chủ demo với LIBRARY_DEMO=1.")
        port = options["port"]
        if not 1 <= port <= 65535:
            raise CommandError("Cổng phải nằm trong khoảng 1–65535.")

        self.stdout.write(f"Thư viện Hẹn Mượn: http://127.0.0.1:{port}/")
        serve(StaticFilesHandler(application), listen=f"127.0.0.1:{port}")

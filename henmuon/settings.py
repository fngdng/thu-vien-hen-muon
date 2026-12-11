import os
from pathlib import Path
from uuid import uuid4

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
DEMO_MODE = os.environ.get("LIBRARY_DEMO") == "1"
SECRET_KEY = os.environ.get("LIBRARY_SECRET_KEY")
if not SECRET_KEY and DEMO_MODE:
    SECRET_KEY = "django-insecure-local-demo-only-hen-muon-keep-on-loopback"
if not SECRET_KEY:
    raise ImproperlyConfigured("Set LIBRARY_SECRET_KEY or enable local LIBRARY_DEMO=1.")

DEBUG = DEMO_MODE and os.environ.get("LIBRARY_DEBUG") == "1"
ALLOWED_HOSTS = os.environ.get("LIBRARY_HOSTS", "localhost,127.0.0.1,[::1]").split(",")
SESSION_COOKIE_SECURE = not DEMO_MODE
CSRF_COOKIE_SECURE = not DEMO_MODE
SECURE_SSL_REDIRECT = not DEMO_MODE

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "circulation",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "henmuon.urls"
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
WSGI_APPLICATION = "henmuon.wsgi.application"
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": os.environ.get("LIBRARY_DB_PATH", str(BASE_DIR / "library.sqlite3")),
        # Serialize write transactions before reading stock or transition state.
        "OPTIONS": {"transaction_mode": "IMMEDIATE", "timeout": 10},
        # A file-backed database exercises the same lock behavior in tests.
        "TEST": {"NAME": str(BASE_DIR / f"test-{uuid4().hex}.sqlite3")},
    },
}
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "vi"
TIME_ZONE = "Asia/Ho_Chi_Minh"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "reader_loans"
LOGOUT_REDIRECT_URL = "catalog"

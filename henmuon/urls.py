from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import include, path

admin.site.site_header = "Quản trị Thư viện Hẹn Mượn"
admin.site.site_title = "Thư viện Hẹn Mượn"

urlpatterns = [
    path("quan-tri/", admin.site.urls),
    path(
        "dang-nhap/",
        LoginView.as_view(
            template_name="circulation/login.html",
            redirect_authenticated_user=True,
        ),
        name="login",
    ),
    path("dang-xuat/", LogoutView.as_view(), name="logout"),
    path("", include("circulation.urls")),
]

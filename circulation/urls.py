from django.urls import path

from . import views

urlpatterns = [
    path("", views.catalog, name="catalog"),
    path("sach/<slug:slug>/", views.book_detail, name="book_detail"),
    path("sach/<slug:slug>/giu/", views.reserve, name="reserve"),
    path("luot-cua-toi/", views.reader_loans, name="reader_loans"),
    path("luot-cua-toi/<uuid:public_id>/", views.loan_detail, name="loan_detail"),
    path("luot-cua-toi/<uuid:public_id>/huy/", views.cancel_reservation, name="cancel_reservation"),
    path("ban-thu-thu/", views.desk, name="desk"),
    path("ban-thu-thu/<uuid:public_id>/<slug:action>/", views.desk_action, name="desk_action"),
]

from django.contrib import admin

from .models import Book, Copy, Loan, Topic


@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name"]


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "topic"]
    list_filter = ["topic"]
    prepopulated_fields = {"slug": ("title",)}
    search_fields = ["title", "author"]


@admin.register(Copy)
class CopyAdmin(admin.ModelAdmin):
    list_display = ["barcode", "book", "circulating"]
    list_filter = ["circulating"]
    search_fields = ["barcode", "book__title"]

    def get_readonly_fields(self, request, obj=None):
        if obj and obj.loans.exists():
            return ("book", "barcode")
        return ()


@admin.register(Loan)
class LoanAdmin(admin.ModelAdmin):
    list_display = ["code", "copy", "reader", "status", "due_date"]
    list_filter = ["status"]
    search_fields = ["reader__username", "copy__barcode", "copy__book__title"]

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

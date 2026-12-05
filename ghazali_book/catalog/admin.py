
from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'book_type',
        'price',
        'is_active',
        'created_at',
    )

    list_filter = (
        'book_type',
        'is_active',
    )

    search_fields = (
        'title',
        'isbn',
        'description',
    )

    ordering = ('-created_at',)

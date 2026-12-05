
from django.db import models


class Book(models.Model):

    BOOK_TYPES = [
        ('printed', 'کتاب چاپی'),
        ('pdf', 'کتاب PDF'),
        ('epub', 'کتاب EPUB'),
        ('audio', 'کتاب صوتی'),
        ('magazine', 'مجله'),
        ('podcast', 'پادکست'),
    ]

    title = models.CharField(max_length=255, verbose_name='عنوان کتاب')
             
    authors = models.ManyToManyField(
        'authors.Author',
        blank=True,
        related_name='books',
        verbose_name='نویسندگان'
    )

    book_type = models.CharField(
        max_length=20,
        choices=BOOK_TYPES,
        default='printed',
        verbose_name='نوع محتوا'
    )

    description = models.TextField(
        blank=True,
        verbose_name='توضیحات'
    )

    price = models.PositiveIntegerField(
        verbose_name='قیمت (تومان)'
    )

    cover = models.ImageField(
        upload_to='books/covers/',
        blank=True,
        null=True,
        verbose_name='تصویر جلد'
    )

    isbn = models.CharField(
        max_length=20,
        blank=True,
        verbose_name='شابک'
    )

    page_count = models.PositiveIntegerField(
        blank=True,
        null=True,
        verbose_name='تعداد صفحات'
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name='فعال بودن'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاریخ ثبت'
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name='آخرین ویرایش'
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'کتاب'
        verbose_name_plural = 'کتاب‌ها'
        ordering = ['-created_at']

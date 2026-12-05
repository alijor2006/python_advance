
from django.db import models


class Author(models.Model):

    first_name = models.CharField(
        max_length=100,
        verbose_name='نام'
    )

    last_name = models.CharField(
        max_length=100,
        verbose_name='نام خانوادگی'
    )

    biography = models.TextField(
        blank=True,
        verbose_name='زندگی‌نامه'
    )

    photo = models.ImageField(
        upload_to='authors/photos/',
        blank=True,
        null=True,
        verbose_name='تصویر نویسنده'
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='تاریخ ثبت'
    )

    def __str__(self):
        return f'{self.first_name} {self.last_name}'

    class Meta:
        verbose_name = 'نویسنده'
        verbose_name_plural = 'نویسندگان'
        ordering = ['last_name', 'first_name']

from django.contrib import admin
from django.utils.html import format_html

from .models import Movie, Series


@admin.register(Movie, Series)
class TitleAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_cover_image', 'points')

    @admin.display(description='Cover image')
    def display_cover_image(self, obj):
        if obj.cover_image:
            return format_html('<img src="{}" width="50" height="50" alt="">', obj.cover_image.url)
        return None

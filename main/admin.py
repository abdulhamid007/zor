from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'has_video', 'has_audio', 'created_at')
    list_filter = ('author',)
    search_fields = ('title', 'author')

    fieldsets = (
        ('Asosiy ma\'lumot', {
            'fields': ('title', 'author', 'description', 'published_date')
        }),
        ('Video', {
            'fields': ('video_file', 'video_url', 'video_title')
        }),
        ('Audio (tinglash)', {
            'fields': ('audio_file', 'audio_title')
        }),
        ('Matn (o\'qish)', {
            'fields': ('full_text',)
        }),
    )
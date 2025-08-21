from django.contrib import admin
from django.utils.html import format_html
from .models import Lecture

class LectureAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'file', 'youtube_link', 'other_info_link')
    search_fields = ('title', 'category')
    list_filter = ('category',)

    def youtube_link(self, obj):
        if obj.youtube_url:
            return format_html('<a href="{}" target="_blank" rel="noopener noreferrer">YouTube</a>', obj.youtube_url)
        return "-"
    youtube_link.short_description = "YouTube Link"

    def other_info_link(self, obj):
        if obj.other_info_url:
            return format_html('<a href="{}" target="_blank" rel="noopener noreferrer">Other Info</a>', obj.other_info_url)
        return "-"
    other_info_link.short_description = "Other Info Link"

admin.site.register(Lecture, LectureAdmin)

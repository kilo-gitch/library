from django.contrib import admin
from .models import PastPaper
from .models import NewsItem
from .models import Ebook
from .models import LibrarianMessage
from .models import Community, RepositoryItem

from .models import GalleryImage







class NewsItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'created_at')  # Display title and creation date in the list view
    search_fields = ('title', 'description')  # Allow search by title or description

admin.site.register(NewsItem, NewsItemAdmin)


class PastPaperAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'year', 'exam_paper', 'file')
    search_fields = ('course_name', 'exam_paper', 'year')
    list_filter = ('course_name', 'year')

admin.site.register(PastPaper, PastPaperAdmin)


class EbookAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'uploaded_at')
    search_fields = ('title', 'description')
    list_filter = ('uploaded_at',)

admin.site.register(Ebook, EbookAdmin)

admin.site.register(LibrarianMessage)


admin.site.register(Community)
admin.site.register(RepositoryItem)


class GalleryImageAdmin(admin.ModelAdmin):
    list_display = ('image',)  # Show only the image in the admin list view

admin.site.register(GalleryImage, GalleryImageAdmin)



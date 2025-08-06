from django.contrib import admin
from .models import BookCategory, Book

@admin.register(BookCategory)
class BookCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'description', 'created_at', 'updated_at']
    search_fields = ['name', 'description']
    list_filter = ['created_at', 'updated_at']
    ordering = ['name']

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'publisher', 'category', 'publish_date', 'distribution_expenses', 'created_at']
    list_filter = ['category', 'publish_date', 'created_at', 'updated_at']
    search_fields = ['title', 'author', 'publisher', 'subtitle']
    date_hierarchy = 'publish_date'
    list_per_page = 20
    ordering = ['-publish_date', 'title']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'subtitle', 'author', 'publisher')
        }),
        ('Classification', {
            'fields': ('category', 'publish_date')
        }),
        ('Financial', {
            'fields': ('distribution_expenses',)
        }),
    )

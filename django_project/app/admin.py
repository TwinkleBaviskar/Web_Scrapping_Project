from django.contrib import admin
from .models import Author, Quote


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'profile_url']
    search_fields = ['name']


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ['text_short', 'author', 'tags_short']
    list_filter = ['author']
    search_fields = ['text', 'author__name']

    def text_short(self, obj):
        return obj.text[:50] + "..." if len(obj.text) > 50 else obj.text

    text_short.short_description = 'Quote'

    def tags_short(self, obj):
        return obj.tags[:30] + "..." if len(obj.tags) > 30 else obj.tags

    tags_short.short_description = 'Tags'
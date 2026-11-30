from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "created_at")
    list_filter = ("created_at", "author")
    search_fields = ("title", "body", "author__username")
    readonly_fields = ("slug", "created_at", "updated_at")
    prepopulated_fields = {"slug": ("title",)}

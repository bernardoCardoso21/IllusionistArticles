from django.contrib import admin

from .models import Article, ArticleImage, Category, Tag


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ["name", "slug", "parent", "created_at"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name"]


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ["name", "slug"]
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ["name"]


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ["title", "author", "status", "category", "published_at", "created_at"]
    list_filter = ["status", "category", "created_at"]
    search_fields = ["title", "excerpt", "body_markdown"]
    prepopulated_fields = {"slug": ("title",)}
    raw_id_fields = ["author"]
    filter_horizontal = ["tags"]
    readonly_fields = ["body_html", "created_at", "updated_at"]
    date_hierarchy = "created_at"


@admin.register(ArticleImage)
class ArticleImageAdmin(admin.ModelAdmin):
    list_display = ["id", "article", "alt_text", "uploaded_at"]
    raw_id_fields = ["article"]

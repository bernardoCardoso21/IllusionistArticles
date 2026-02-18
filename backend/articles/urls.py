from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r"my/articles", views.MyArticleViewSet, basename="my-articles")
router.register(r"admin/articles", views.AdminArticleViewSet, basename="admin-articles")

urlpatterns = [
    path("articles/", views.PublicArticleListView.as_view(), name="article-list"),
    path("articles/search/", views.ArticleSearchView.as_view(), name="article-search"),
    path("articles/<slug:slug>/", views.PublicArticleDetailView.as_view(), name="article-detail"),
    path("categories/", views.CategoryListView.as_view(), name="category-list"),
    path("tags/", views.TagListView.as_view(), name="tag-list"),
    path("my/images/", views.ImageUploadView.as_view(), name="image-upload"),
    path("", include(router.urls)),
]

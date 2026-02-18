from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector
from rest_framework import generics, permissions, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from accounts.permissions import IsAdminOrEditor, IsAuthor

from .filters import ArticleFilter
from .models import Article, ArticleImage, Category, Tag
from .serializers import (
    ArticleAdminSerializer,
    ArticleDetailSerializer,
    ArticleImageSerializer,
    ArticleListSerializer,
    ArticleWriteSerializer,
    CategorySerializer,
    TagSerializer,
)


# ---------------------------------------------------------------------------
# Public endpoints
# ---------------------------------------------------------------------------


class PublicArticleListView(generics.ListAPIView):
    """GET /api/articles/ — list published articles."""

    serializer_class = ArticleListSerializer
    permission_classes = [permissions.AllowAny]
    filterset_class = ArticleFilter

    def get_queryset(self):
        return (
            Article.objects.filter(status=Article.Status.PUBLISHED)
            .select_related("author", "category")
            .prefetch_related("tags")
            .order_by("-published_at")
        )


class PublicArticleDetailView(generics.RetrieveAPIView):
    """GET /api/articles/{slug}/ — single published article."""

    serializer_class = ArticleDetailSerializer
    permission_classes = [permissions.AllowAny]
    lookup_field = "slug"

    def get_queryset(self):
        return (
            Article.objects.filter(status=Article.Status.PUBLISHED)
            .select_related("author", "category")
            .prefetch_related("tags")
        )


class ArticleSearchView(generics.ListAPIView):
    """GET /api/articles/search/?q= — full-text search."""

    serializer_class = ArticleListSerializer
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        query = self.request.query_params.get("q", "").strip()
        if not query:
            return Article.objects.none()

        search_vector = SearchVector("title", weight="A") + SearchVector(
            "excerpt", weight="B"
        ) + SearchVector("body_markdown", weight="C")
        search_query = SearchQuery(query)

        return (
            Article.objects.filter(status=Article.Status.PUBLISHED)
            .annotate(rank=SearchRank(search_vector, search_query))
            .filter(rank__gte=0.01)
            .select_related("author", "category")
            .prefetch_related("tags")
            .order_by("-rank")
        )


class CategoryListView(generics.ListAPIView):
    """GET /api/categories/ — list all categories."""

    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]
    queryset = Category.objects.all()
    pagination_class = None


class TagListView(generics.ListAPIView):
    """GET /api/tags/ — list all tags."""

    serializer_class = TagSerializer
    permission_classes = [permissions.AllowAny]
    queryset = Tag.objects.all()
    pagination_class = None


# ---------------------------------------------------------------------------
# Writer endpoints
# ---------------------------------------------------------------------------


class MyArticleViewSet(viewsets.ModelViewSet):
    """
    /api/my/articles/ — writer's own articles.
    - list: all statuses
    - create: new draft
    - update: only drafts/rejected
    - delete: only drafts
    """

    permission_classes = [permissions.IsAuthenticated]

    def get_serializer_class(self):
        if self.action in ("list",):
            return ArticleListSerializer
        if self.action in ("retrieve",):
            return ArticleDetailSerializer
        return ArticleWriteSerializer

    def get_queryset(self):
        return (
            Article.objects.filter(author=self.request.user)
            .select_related("author", "category")
            .prefetch_related("tags")
        )

    def perform_create(self, serializer):
        serializer.save(author=self.request.user, status=Article.Status.DRAFT)

    def perform_update(self, serializer):
        article = self.get_object()
        if article.status not in (Article.Status.DRAFT, Article.Status.REJECTED):
            from rest_framework.exceptions import PermissionDenied

            raise PermissionDenied("Can only edit draft or rejected articles.")
        serializer.save()

    def perform_destroy(self, instance):
        if instance.status != Article.Status.DRAFT:
            from rest_framework.exceptions import PermissionDenied

            raise PermissionDenied("Can only delete draft articles.")
        instance.delete()

    @action(detail=True, methods=["post"])
    def submit(self, request, pk=None):
        """POST /api/my/articles/{id}/submit/ — submit for review."""
        article = self.get_object()
        if article.status not in (Article.Status.DRAFT, Article.Status.REJECTED):
            return Response(
                {"detail": "Only draft or rejected articles can be submitted."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        article.submit_for_review()
        return Response({"detail": "Article submitted for review."})


# ---------------------------------------------------------------------------
# Admin / Editor endpoints
# ---------------------------------------------------------------------------


class AdminArticleViewSet(viewsets.ReadOnlyModelViewSet):
    """
    /api/admin/articles/ — admin/editor view of all articles.
    """

    serializer_class = ArticleAdminSerializer
    permission_classes = [IsAdminOrEditor]
    filterset_fields = ["status"]

    def get_queryset(self):
        return (
            Article.objects.all()
            .select_related("author", "category")
            .prefetch_related("tags")
        )

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        """POST /api/admin/articles/{id}/approve/ — publish article."""
        article = self.get_object()
        if article.status != Article.Status.IN_REVIEW:
            return Response(
                {"detail": "Only in-review articles can be approved."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        article.publish()
        return Response({"detail": "Article published."})

    @action(detail=True, methods=["post"])
    def reject(self, request, pk=None):
        """POST /api/admin/articles/{id}/reject/ — reject with feedback."""
        article = self.get_object()
        if article.status != Article.Status.IN_REVIEW:
            return Response(
                {"detail": "Only in-review articles can be rejected."},
                status=status.HTTP_400_BAD_REQUEST,
            )
        feedback = request.data.get("feedback", "")
        article.reject(feedback=feedback)
        return Response({"detail": "Article rejected."})


# ---------------------------------------------------------------------------
# Image upload
# ---------------------------------------------------------------------------


class ImageUploadView(generics.CreateAPIView):
    """POST /api/my/images/ — upload image, returns URL."""

    serializer_class = ArticleImageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save()

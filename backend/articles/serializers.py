from rest_framework import serializers

from accounts.serializers import AuthorSerializer

from .models import Article, ArticleImage, Category, Tag


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug", "description", "parent"]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name", "slug"]


class ArticleListSerializer(serializers.ModelSerializer):
    """Serializer for article list views (no body)."""

    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "excerpt", "featured_image",
            "status", "author", "category", "tags",
            "published_at", "created_at",
        ]


class ArticleDetailSerializer(serializers.ModelSerializer):
    """Serializer for article detail views (includes rendered HTML)."""

    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "excerpt",
            "body_html", "featured_image",
            "status", "author", "category", "tags",
            "published_at", "created_at", "updated_at",
            "meta_title", "meta_description",
        ]


class ArticleWriteSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating articles (writer dashboard)."""

    tags = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Tag.objects.all(), required=False
    )

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "excerpt", "body_markdown",
            "featured_image", "category", "tags",
            "meta_title", "meta_description",
        ]
        read_only_fields = ["id", "slug"]

    def create(self, validated_data):
        tags = validated_data.pop("tags", [])
        article = Article.objects.create(**validated_data)
        article.tags.set(tags)
        return article

    def update(self, instance, validated_data):
        tags = validated_data.pop("tags", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if tags is not None:
            instance.tags.set(tags)
        return instance


class ArticleAdminSerializer(serializers.ModelSerializer):
    """Serializer for admin article list (includes markdown + status)."""

    author = AuthorSerializer(read_only=True)
    category = CategorySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Article
        fields = [
            "id", "title", "slug", "excerpt",
            "body_markdown", "body_html", "featured_image",
            "status", "rejection_feedback",
            "author", "category", "tags",
            "published_at", "created_at", "updated_at",
        ]


class ArticleImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ArticleImage
        fields = ["id", "article", "image", "alt_text", "uploaded_at"]
        read_only_fields = ["id", "uploaded_at"]

    def validate_image(self, value):
        max_size = 5 * 1024 * 1024  # 5 MB
        if value.size > max_size:
            raise serializers.ValidationError("Image file size must be under 5 MB.")
        allowed_types = ["image/jpeg", "image/png", "image/gif", "image/webp"]
        if value.content_type not in allowed_types:
            raise serializers.ValidationError(
                f"Unsupported image type. Allowed: {', '.join(allowed_types)}"
            )
        return value

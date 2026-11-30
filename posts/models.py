from django.conf import settings
from django.db import models
from django.utils.text import slugify


class Post(models.Model):
    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    body = models.TextField()
    cover_image = models.ImageField(
        upload_to="journal/covers/",
        blank=True,
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="journal_posts",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)[:200] or "journal-entry"
            self.slug = base_slug
            suffix = 2
            while (
                Post.objects.filter(slug=self.slug)
                .exclude(pk=self.pk)
                .exists()
            ):
                suffix_text = f"-{suffix}"
                self.slug = f"{base_slug[:200 - len(suffix_text)]}{suffix_text}"
                suffix += 1
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

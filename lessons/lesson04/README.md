# Lesson 4 — Django ORM

**Goal:** query and save entries through Django's object-relational mapper.

1. In `posts/views.py`, follow the queryset used to display entries and the
   title/body search.
2. Create and inspect an entry from the shell:

   ```powershell
   python manage.py shell
   ```

   ```python
   from django.contrib.auth import get_user_model
   from posts.models import Post
   author = get_user_model().objects.first()
   entry = Post.objects.create(title="ORM practice", body="A sample entry.", author=author)
   Post.objects.filter(title__icontains="practice").first()
   ```

**Try it:** order entries by title in the shell, then compare that with the
default ordering in `Post.Meta`.

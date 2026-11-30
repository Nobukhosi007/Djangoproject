# Lesson 6 — Pages, URLs, and slugs

**Goal:** give each entry a readable detail page and a stable URL.

1. Trace `post_detail` from `posts/urls.py` to `posts/views.py`.
2. Review how `Post.save()` creates a unique slug in `posts/models.py`.
3. Open an entry from the journal list. Its detail route is `/posts/<slug>/`.

**Try it:** add a new named route with a path converter and link it from a
template using `{% url %}`.

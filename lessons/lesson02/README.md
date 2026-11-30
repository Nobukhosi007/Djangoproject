# Lesson 2 — Django apps and templates

**Goal:** separate journal features into a Django app and render them with
reusable templates.

1. Review `posts/apps.py`, `posts/urls.py`, and `posts/views.py`.
2. Follow the `posts` URL include from `myproject/urls.py`.
3. Compare `templates/base.html` with the templates in `templates/posts/`.
   The page templates extend the shared layout instead of repeating it.
4. Run `python manage.py runserver` and open `/`.

**Try it:** add a page to the `posts` app with a named URL and a template that
extends `base.html`.

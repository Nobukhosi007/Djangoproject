# Lesson 11 — User authorization

**Goal:** ensure only the owner (or a staff member) can edit an entry.

1. Review the author relationship on `Post`.
2. Inspect `post_create` and `post_edit` in `posts/views.py`.
3. Run `python manage.py test posts` and review the test that checks a different
   user receives HTTP 403 when trying to edit the entry.

**Try it:** add a delete action and apply the same ownership rule before
deleting an entry.

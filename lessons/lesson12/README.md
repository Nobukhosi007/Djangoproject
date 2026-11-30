# Lesson 12 — Custom forms

**Goal:** validate and render entry forms, including optional image uploads.

1. Review `PostForm` and its widgets in `posts/forms.py`.
2. Inspect `templates/posts/form.html`: it includes a CSRF token, field errors,
   and the multipart encoding required for files.
3. The create and edit views validate the form before saving it.

**Try it:** add a form-level validation rule, then test both a valid submission
and an invalid one.

# Lesson 5 — Django admin

**Goal:** manage journal entries through Django's built-in administration site.

1. Review the `PostAdmin` options in `posts/admin.py`.
2. Create an administrator and start the development server:

   ```powershell
   python manage.py createsuperuser
   python manage.py runserver
   ```

3. Sign in at `/admin/` and inspect the entry list, filters, and search.

**Try it:** add a useful field to `list_display` or `list_filter`.

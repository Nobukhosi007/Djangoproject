# Lesson 3 — Models and migrations

**Goal:** define journal data as a Django model and create its database schema.

1. Read the `Post` fields and `Meta` options in `posts/models.py`.
2. Generate and apply the schema changes:

   ```powershell
   python manage.py makemigrations posts
   python manage.py migrate
   ```

3. Inspect the generated migration in `posts/migrations/`.

**Try it:** add a short subtitle field to `Post`, then make and apply a new
migration.

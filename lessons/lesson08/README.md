# Lesson 8 — Challenge

**Goal:** extend the journal with a useful search feature.

1. Follow the `q` query parameter in `posts/views.py`.
2. Use the search box in `templates/posts/list.html` to find text in a title or
   entry body.
3. Run the focused tests:

   ```powershell
   python manage.py test posts
   ```

**Challenge:** add a category field and a category filter without breaking
search or the empty-results message.

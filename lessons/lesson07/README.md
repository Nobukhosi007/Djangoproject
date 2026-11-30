# Lesson 7 — Images

**Goal:** upload and display an entry cover image.

1. Install the project dependencies, including Pillow:

   ```powershell
   python -m pip install -r requirements.txt
   ```

2. Review `Post.cover_image`, `MEDIA_ROOT`, and `MEDIA_URL`.
3. The entry form uses `multipart/form-data`; the list and detail templates show
   an image only when an entry has one.

**Try it:** create an entry with an image, then check that it is stored beneath
`media/journal/covers/`.

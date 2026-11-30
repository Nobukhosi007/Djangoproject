from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.test.utils import override_settings
from django.urls import reverse
from PIL import Image

from .models import Post


class JournalTests(TestCase):
    def setUp(self):
        user_model = get_user_model()
        self.author = user_model.objects.create_user(
            username="writer",
            password="CoursePass!123",
        )
        self.reader = user_model.objects.create_user(
            username="reader",
            password="CoursePass!456",
        )
        self.post = Post.objects.create(
            title="A first entry",
            body="A short note for the journal.",
            author=self.author,
        )

    def test_journal_and_about_pages_render(self):
        self.assertEqual(self.client.get(reverse("home")).status_code, 200)
        self.assertEqual(self.client.get("/about/").status_code, 200)

    def test_post_slug_is_generated_and_detail_is_available(self):
        self.assertEqual(self.post.slug, "a-first-entry")
        response = self.client.get(
            reverse("post_detail", kwargs={"slug": self.post.slug})
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.post.title)

    def test_duplicate_titles_receive_distinct_slugs(self):
        another_post = Post.objects.create(
            title=self.post.title,
            body="Another note.",
            author=self.author,
        )
        self.assertEqual(another_post.slug, "a-first-entry-2")

    def test_search_filters_entries(self):
        response = self.client.get(reverse("home"), {"q": "first"})
        self.assertContains(response, self.post.title)
        response = self.client.get(reverse("home"), {"q": "not found"})
        self.assertNotContains(response, self.post.title)

    def test_create_requires_login_and_assigns_current_user(self):
        response = self.client.get(reverse("post_create"))
        self.assertRedirects(
            response,
            f"{reverse('login')}?next={reverse('post_create')}",
        )

        self.client.force_login(self.reader)
        response = self.client.post(
            reverse("post_create"),
            {"title": "Reader entry", "body": "Created by the reader."},
        )
        created_post = Post.objects.get(title="Reader entry")
        self.assertRedirects(
            response,
            reverse("post_detail", kwargs={"slug": created_post.slug}),
        )
        self.assertEqual(created_post.author, self.reader)

    def test_only_owner_can_edit_post(self):
        self.client.force_login(self.reader)
        response = self.client.get(
            reverse("post_edit", kwargs={"slug": self.post.slug})
        )
        self.assertEqual(response.status_code, 403)

        self.client.force_login(self.author)
        response = self.client.post(
            reverse("post_edit", kwargs={"slug": self.post.slug}),
            {"title": "Updated entry", "body": "Revised text."},
        )
        self.assertRedirects(
            response,
            reverse("post_detail", kwargs={"slug": self.post.slug}),
        )
        self.post.refresh_from_db()
        self.assertEqual(self.post.title, "Updated entry")

    def test_registration_saves_new_user(self):
        response = self.client.post(
            reverse("register"),
            {
                "username": "new_writer",
                "email": "new@example.com",
                "password1": "A-Secure-Course-Password-839!",
                "password2": "A-Secure-Course-Password-839!",
            },
        )
        self.assertRedirects(response, reverse("login"))
        self.assertTrue(
            get_user_model().objects.filter(username="new_writer").exists()
        )

    def test_login_and_logout(self):
        response = self.client.post(
            reverse("login"),
            {"username": "writer", "password": "CoursePass!123"},
        )
        self.assertRedirects(response, reverse("home"))
        self.assertEqual(int(self.client.session["_auth_user_id"]), self.author.pk)

        response = self.client.post(reverse("logout"))
        self.assertRedirects(response, reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_create_accepts_valid_cover_image(self):
        self.client.force_login(self.author)
        image_buffer = BytesIO()
        Image.new("RGB", (1, 1), color="blue").save(image_buffer, format="PNG")
        uploaded_image = SimpleUploadedFile(
            "cover.png",
            image_buffer.getvalue(),
            content_type="image/png",
        )

        with TemporaryDirectory() as media_dir:
            with override_settings(MEDIA_ROOT=media_dir):
                response = self.client.post(
                    reverse("post_create"),
                    {
                        "title": "Image entry",
                        "body": "An entry with a cover image.",
                        "cover_image": uploaded_image,
                    },
                )
                self.assertEqual(response.status_code, 302)
                post = Post.objects.get(title="Image entry")
                self.assertTrue(Path(post.cover_image.path).is_file())

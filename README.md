# Django Course — Lessons 1–12

This is an original, progressively built Django learning project based on the
12-chapter sequence in the linked course. The project at the workspace root is
the finished checkpoint; the `lessons` folder has one guide for each chapter.
It is a learning example, not production deployment configuration.

## Windows setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Open http://127.0.0.1:8000/ for the journal, `/about/` for the About page, or
`/admin/` for Django's admin. Register from `/users/register/`; signed-in users
can create and edit their own entries. Uploaded images are stored under
`media/`.

## Lesson order

0. [Virtual environment setup](lessons/lesson00/README.md) — create and activate
   an isolated Python environment and install dependencies.
1. Introduction and setup — workspace setup and static pages.
2. [Django apps and templates](lessons/lesson02/README.md) — the `posts` app,
   URL configuration, and templates.
3. [Models and migrations](lessons/lesson03/README.md) — the journal entry model
   and schema migrations.
4. [Django ORM](lessons/lesson04/README.md) — create, filter, and retrieve
   entries through the ORM.
5. [Django admin](lessons/lesson05/README.md) — manage entries in the built-in
   admin.
6. [Pages, URLs, and slugs](lessons/lesson06/README.md) — entry detail pages
   using readable unique URLs.
7. [Images](lessons/lesson07/README.md) — upload and display entry cover images.
8. [Challenge](lessons/lesson08/README.md) — extend the journal with search and
   filtering.
9. [User registration](lessons/lesson09/README.md) — create accounts with
   Django's validated user form.
10. [User login and authentication](lessons/lesson10/README.md) — sign in, sign
    out, and authenticated UI.
11. [User authorization](lessons/lesson11/README.md) — restrict entry changes to
    their owner.
12. [Custom forms](lessons/lesson12/README.md) — style and validate entry forms,
    including image uploads.

Start with Lesson 0, then follow the numbered guides in order. The source code
is in the root project and each guide points to the files that implement that
chapter.

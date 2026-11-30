# Lesson 9 — User registration

**Goal:** let a visitor create an account using Django's password validation.

1. Review `RegistrationForm` in `users/forms.py` and the registration view in
   `users/views.py`.
2. Open `/users/register/`, submit the form, and inspect its validation errors
   by using a weak password or mismatched passwords.
3. The form saves a Django user; passwords are stored using Django's password
   hashing, not as plain text.

**Try it:** add a required profile field using a separate profile model rather
than changing Django's built-in user model.

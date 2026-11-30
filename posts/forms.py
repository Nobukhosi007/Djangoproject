from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ("title", "body", "cover_image")
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "placeholder": "A clear title for your entry",
                    "autocomplete": "off",
                }
            ),
            "body": forms.Textarea(
                attrs={
                    "rows": 10,
                    "placeholder": "Write your entry...",
                }
            ),
            "cover_image": forms.ClearableFileInput(
                attrs={"accept": "image/*"}
            ),
        }

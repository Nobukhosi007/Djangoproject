from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def post_list(request):
    posts = Post.objects.select_related("author").all()
    query = request.GET.get("q", "").strip()
    if query:
        posts = posts.filter(title__icontains=query) | posts.filter(
            body__icontains=query
        )
    return render(request, "home.html", {"posts": posts, "query": query})


def post_detail(request, slug):
    post = get_object_or_404(
        Post.objects.select_related("author"),
        slug=slug,
    )
    return render(request, "posts/detail.html", {"post": post})


@login_required
def post_create(request):
    form = PostForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        post = form.save(commit=False)
        post.author = request.user
        post.save()
        return redirect("post_detail", slug=post.slug)
    return render(request, "posts/form.html", {"form": form, "is_edit": False})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if post.author_id != request.user.id and not request.user.is_staff:
        raise PermissionDenied

    form = PostForm(
        request.POST or None,
        request.FILES or None,
        instance=post,
    )
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("post_detail", slug=post.slug)
    return render(request, "posts/form.html", {"form": form, "is_edit": True})

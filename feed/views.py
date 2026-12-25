from django import forms
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .models import Post


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ["body"]  # author and university come from the signed-in user


@login_required
def feed(request):
    me = request.user
    if me.status != "verified" or not me.university_id:
        return redirect("home")
    form = PostForm(request.POST or None)
    if form.is_valid():
        form.instance.author, form.instance.university = me, me.university
        form.save()
        return redirect("feed")
    posts = Post.objects.filter(university=me.university).select_related("author").order_by("-created_at")[:30]
    return render(request, "feed/feed.html", {"form": form, "posts": posts})

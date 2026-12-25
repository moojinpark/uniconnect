from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render

from .forms import SignUpForm
from .models import User


def signup(request):
    form = SignUpForm(request.POST or None)
    if form.is_valid():
        login(request, form.save(), backend="django.contrib.auth.backends.ModelBackend")
        return redirect("home")
    return render(request, "accounts/form.html", {"form": form, "title": "Sign up"})


@login_required
def home(request):
    return render(request, "accounts/home.html")


@login_required
def review_queue(request):
    me = request.user
    pending = User.objects.filter(status=User.Status.PENDING).exclude(pk=me.pk).order_by("date_joined")
    if not me.is_superuser:
        if (me.role, me.status) != (User.Role.UNI_ADMIN, User.Status.VERIFIED):
            raise Http404
        pending = pending.filter(university_id=me.university_id)
    if request.method == "POST":
        pk = request.POST.get("user", "")
        user = get_object_or_404(pending, pk=pk if pk.isdigit() else None)
        decision = request.POST.get("decision")
        if decision in (User.Status.VERIFIED, User.Status.REJECTED):
            user.review(me, decision)
        return redirect("review_queue")
    return render(request, "accounts/review.html", {"pending": pending[:50]})

from django.conf import settings
from django.db import models


class Post(models.Model):
    university = models.ForeignKey("accounts.University", models.PROTECT)
    author = models.ForeignKey(settings.AUTH_USER_MODEL, models.CASCADE)
    body = models.TextField(max_length=2000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [models.Index(fields=["university", "-created_at"], name="post_uni_recent")]
        constraints = [models.CheckConstraint(condition=~models.Q(body=""), name="post_not_empty")]

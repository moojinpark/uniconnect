from django.contrib.auth.models import AbstractUser
from django.core.exceptions import PermissionDenied
from django.db import models
from django.utils import timezone


class University(models.Model):
    name = models.CharField(max_length=200, unique=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = "student"
        STAFF = "staff"
        UNI_ADMIN = "uni_admin"

    class Status(models.TextChoices):
        PENDING = "pending"
        VERIFIED = "verified"
        REJECTED = "rejected"

    email = models.EmailField(unique=True)
    university = models.ForeignKey(University, models.PROTECT, null=True, blank=True)
    role = models.CharField(max_length=20, choices=Role, default=Role.STUDENT)
    status = models.CharField(max_length=20, choices=Status, default=Status.PENDING)
    matric_no = models.CharField(max_length=40, blank=True)
    reviewed_by = models.ForeignKey("self", models.PROTECT, null=True, blank=True, related_name="+")
    reviewed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=["university", "matric_no"], condition=~models.Q(matric_no=""), name="unique_matric_per_university"),
            models.CheckConstraint(condition=models.Q(role__in=["student", "staff", "uni_admin"]), name="valid_role"),
            models.CheckConstraint(condition=models.Q(status__in=["pending", "verified", "rejected"]), name="valid_status"),
            models.CheckConstraint(condition=models.Q(university__isnull=False) | models.Q(is_superuser=True), name="university_required"),
        ]

    def save(self, *args, **kwargs):
        self.matric_no = self.matric_no.strip().upper()
        super().save(*args, **kwargs)

    def review(self, reviewer, status):
        """Only a superuser or a verified admin of the same university may decide."""
        same_uni_admin = (
            reviewer.role == self.Role.UNI_ADMIN
            and reviewer.status == self.Status.VERIFIED
            and reviewer.university_id == self.university_id
        )
        if reviewer.pk == self.pk or not reviewer.is_active or not (reviewer.is_superuser or same_uni_admin):
            raise PermissionDenied
        self.status = self.Status(status)
        self.reviewed_by, self.reviewed_at = reviewer, timezone.now()
        self.save(update_fields=["status", "reviewed_by", "reviewed_at", "matric_no"])

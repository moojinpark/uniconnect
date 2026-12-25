from django.core.exceptions import PermissionDenied
from django.db import IntegrityError
from django.test import TestCase

from .models import University, User


class AccountTests(TestCase):
    def setUp(self):
        self.fubk = University.objects.create(name="FUBK")
        self.other = University.objects.create(name="Other")
        self.student = self.make("student", self.fubk, matric_no="ug/1")

    def make(self, name, university, **extra):
        return User.objects.create_user(name, f"{name}@example.test", "pw", university=university, **extra)

    def admin_of(self, name, university):
        return self.make(name, university, role="uni_admin", status="verified")

    def test_own_university_admin_can_verify(self):
        self.student.review(self.admin_of("a", self.fubk), "verified")
        self.student.refresh_from_db()
        self.assertEqual(self.student.status, "verified")

    def test_everyone_else_is_refused(self):
        for reviewer in (self.admin_of("b", self.other), self.make("peer", self.fubk), self.student):
            with self.assertRaises(PermissionDenied):
                self.student.review(reviewer, "verified")

    def test_matric_is_unique_ignoring_case_and_spaces(self):
        with self.assertRaises(IntegrityError):
            self.make("copy", self.fubk, matric_no=" UG/1 ")

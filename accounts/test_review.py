from django.test import TestCase

from .models import University, User


class ReviewQueueTests(TestCase):
    def setUp(self):
        a = University.objects.create(name="A")
        b = University.objects.create(name="B")
        self.admin = self.make("admin", a, role="uni_admin", status="verified")
        self.mine = self.make("mine", a)
        self.theirs = self.make("theirs", b)

    def make(self, name, university, **extra):
        return User.objects.create_user(name, f"{name}@example.test", "pw", university=university, **extra)

    def decide(self, user, decision):
        return self.client.post("/review/", {"user": user.pk, "decision": decision})

    def test_admin_sees_and_decides_only_own_university(self):
        self.client.force_login(self.admin)
        page = self.client.get("/review/")
        self.assertContains(page, "mine@")
        self.assertNotContains(page, "theirs@")
        self.assertEqual(self.decide(self.theirs, "verified").status_code, 404)
        self.decide(self.mine, "rejected")
        self.mine.refresh_from_db()
        self.assertEqual(self.mine.status, "rejected")

    def test_students_cannot_use_the_queue(self):
        self.client.force_login(self.mine)
        self.assertEqual(self.client.get("/review/").status_code, 404)
        self.assertEqual(self.decide(self.theirs, "verified").status_code, 404)

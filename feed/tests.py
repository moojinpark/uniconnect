from django.test import TestCase

from accounts.models import University, User

from .models import Post


class FeedTests(TestCase):
    def setUp(self):
        self.a = University.objects.create(name="A")
        self.b = University.objects.create(name="B")

    def make(self, name, university, **extra):
        return User.objects.create_user(name, f"{name}@example.test", "pw", university=university, **extra)

    def test_posts_stay_inside_one_university(self):
        other = self.make("other", self.b, status="verified")
        Post.objects.create(university=self.b, author=other, body="news from B")
        self.client.force_login(self.make("amina", self.a, status="verified"))
        self.client.post("/feed/", {"body": "news from A", "university": self.b.pk})
        page = self.client.get("/feed/")
        self.assertContains(page, "news from A")
        self.assertNotContains(page, "news from B")
        self.assertEqual(Post.objects.get(body="news from A").university, self.a)

    def test_unverified_students_cannot_post(self):
        self.client.force_login(self.make("new", self.a))
        self.assertRedirects(self.client.post("/feed/", {"body": "hi"}), "/")
        self.assertFalse(Post.objects.exists())

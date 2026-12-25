from django.test import TestCase

from .models import University, User


class LockoutTests(TestCase):
    def test_right_password_is_blocked_after_five_failures(self):
        university = University.objects.create(name="A")
        User.objects.create_user("amina", "amina@example.test", "right-Passphrase-42", university=university)
        for _ in range(5):
            self.client.post("/login/", {"username": "amina", "password": "wrong"})
        response = self.client.post("/login/", {"username": "amina", "password": "right-Passphrase-42"})
        self.assertEqual(response.status_code, 429)
        self.assertNotIn("_auth_user_id", self.client.session)

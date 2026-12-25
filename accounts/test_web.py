from django.test import TestCase

from .models import University, User

PASSWORD = "a-long-Passphrase-42"


class SignUpTests(TestCase):
    def setUp(self):
        self.uni = University.objects.create(name="FUBK")

    def signup(self, name, password=PASSWORD, **extra):
        data = {"username": name, "email": f"{name}@example.test", "university": self.uni.pk,
                "matric_no": "ug/7", "password1": password, "password2": password, **extra}
        return self.client.post("/signup/", data)

    def test_new_account_is_a_pending_student(self):
        self.assertRedirects(self.signup("amina", role="uni_admin", status="verified"), "/")
        user = User.objects.get()
        self.assertEqual((user.role, user.status, user.matric_no), ("student", "pending", "UG/7"))

    def test_duplicate_matric_shows_an_error(self):
        self.signup("amina")
        self.client.logout()
        self.assertEqual(self.signup("bello", matric_no=" UG/7 ").status_code, 200)
        self.assertEqual(User.objects.count(), 1)

    def test_weak_password_is_refused(self):
        self.assertEqual(self.signup("amina", password="12345678").status_code, 200)
        self.assertFalse(User.objects.exists())

    def test_login_and_logout(self):
        self.signup("amina")
        self.client.logout()
        self.assertRedirects(self.client.get("/"), "/login/?next=/")
        self.assertRedirects(self.client.post("/login/", {"username": "amina", "password": PASSWORD}), "/")
        self.client.post("/logout/")
        self.assertEqual(self.client.get("/").status_code, 302)

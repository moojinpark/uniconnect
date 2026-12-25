from django.contrib.auth.forms import UserCreationForm

from .models import User


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ["username", "email", "university", "matric_no"]  # never role or status

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["university"].required = self.fields["matric_no"].required = True

    def clean_matric_no(self):
        return self.cleaned_data["matric_no"].strip().upper()

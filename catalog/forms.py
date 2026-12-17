from django.contrib.auth.forms import UserCreationForm
from .models import Profile

class RegisterForm(UserCreationForm):
    class Meta:
        model = Profile
        fields = ["username", "first_name", "last_name", "email"] 
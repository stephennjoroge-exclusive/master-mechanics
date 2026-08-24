from django.contrib.auth.forms import UserCreationForm
from .models import User

class UserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ['email']

class UserChangeForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['email']
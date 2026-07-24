from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ["email", "password1", "password2"]


class LoginForm(forms.Form):
    email = forms.EmailField(label="Email")
    password = forms.CharField(label="Password", widget=forms.PasswordInput)

    def clean(self):
        email = self.cleaned_data.get("email")
        password = self.cleaned_data.get("password")

        if email and password:
            try:
                db_user = User.objects.get(email=email)
            except User.DoesNotExist:
                raise forms.ValidationError("bhai user chaina. banau na yar")

            user = authenticate(username=db_user.username, password=password)
            if user is None:
                raise forms.ValidationError("haina ho kasto password birseko")

            self.cleaned_data["user"] = user

        return self.cleaned_data

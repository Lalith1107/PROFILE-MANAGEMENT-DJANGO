from django import forms
from django.contrib.auth.models import User
from captcha.fields import CaptchaField
from .models import Profile


class LoginForm(forms.Form):
    username = forms.CharField(
        max_length=150,
        label="Username",
        widget=forms.TextInput(attrs={
            "autocomplete": "off"
        })
    )

    password = forms.CharField(
        label="Password",
        widget=forms.PasswordInput(attrs={
            "autocomplete": "new-password"
        })
    )

    captcha = CaptchaField(label="Captcha")


class UserRegistrationForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput, label="Password")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirm Password")

    # ✅ ONLY allowed roles here
    ROLE_CHOICES = (
        ('employee', 'Employee'),
        ('team_lead', 'Team Lead'),
    )

    role = forms.ChoiceField(choices=ROLE_CHOICES, label="Role")

    class Meta:
        model = User 
        fields = ['username', 'email', 'password']
    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")

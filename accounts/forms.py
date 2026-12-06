
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from django.utils.text import slugify


class UserRegisterForm(UserCreationForm):

    # Remove the username field from the registration form
    username = None

    first_name = forms.CharField(
        max_length=150,
        required=True,
        label="Full Name",
        widget=forms.TextInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your full name"
        })
    )

    email = forms.EmailField(
        required=True,
        label="Email Address",
        widget=forms.EmailInput(attrs={
            "class": "form-control",
            "placeholder": "Enter your email address"
        })
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("first_name", "email")

    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email address is already registered."
            )

        return email

    def save(self, commit=True):

        user = super().save(commit=False)

        # Store the entered name
        user.first_name = self.cleaned_data["first_name"]

        # Store email in lowercase
        user.email = self.cleaned_data["email"]

        # Generate an internal username automatically
        email_name = user.email.split("@")[0]
        base_username = slugify(email_name) or "nature_user"

        username = base_username[:150]
        counter = 1

        while User.objects.filter(username=username).exists():

            suffix = f"_{counter}"
            username = (
                base_username[:150 - len(suffix)] + suffix
            )

            counter += 1

        user.username = username

        if commit:
            user.save()

        return user

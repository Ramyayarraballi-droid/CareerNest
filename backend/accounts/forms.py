from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class UserRegistrationForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'role'
        ]


class UserProfileForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'first_name',
            'last_name',
            'email',
            'phone_number',
            'location',
            'bio',
            'resume'
        ]

        widgets = {
            'bio': forms.Textarea(attrs={
                'rows': 4,
                'placeholder': 'Tell us about yourself'
            })
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')

        if resume and resume.size > 5 * 1024 * 1024:
            raise forms.ValidationError(
                'Resume size must not exceed 5 MB.'
            )

        return resume
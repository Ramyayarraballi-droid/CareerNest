from django import forms
from .models import Job

class JobForm(forms.ModelForm):

    class Meta:
        model = Job

        fields = [
            'title',
            'company_name',
            'location',
            'salary',
            'description'
        ]

        widgets = {
            'description': forms.Textarea(
                attrs={'rows': 5}
            ),
        }

from django import forms
from .models import CommunityPost


class CommunityPostForm(forms.ModelForm):

    class Meta:
        model = CommunityPost

        fields = [
            'title',
            'image',
            'experience',
            'location',
            'visit_date',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Give your story a title'
            }),

            'image': forms.ClearableFileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            }),

            'experience': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 6,
                'placeholder': 'Share your nature experience...'
            }),

            'location': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Where did you visit? (Optional)'
            }),

            'visit_date': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()

        if not title:
            raise forms.ValidationError(
                'Please enter a story title.'
            )

        return title

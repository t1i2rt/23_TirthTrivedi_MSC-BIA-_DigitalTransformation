from django import forms

from .models import TodoTask


class TodoTaskForm(forms.ModelForm):
    class Meta:
        model = TodoTask
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(
                attrs={'class': 'form-control', 'placeholder': 'What needs to be done?'}
            ),
            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder': 'Add a few details (optional)',
                }
            ),
        }

    def clean_title(self):
        title = self.cleaned_data['title'].strip()
        if not title:
            raise forms.ValidationError('Please enter a task title.')
        return title

from django import forms
from .models import ContactMessage

class ContactForm(forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ('name', 'email', 'subject', 'message')
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control bg-main text-main border-line py-2',
                'placeholder': 'Your Name',
                'id': 'name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control bg-main text-main border-line py-2',
                'placeholder': 'yourname@-mail.com',
                'id': 'email',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control bg-main text-main border-line py-2',
                'placeholder': 'What would you like to discuss?',
                'id': 'subject',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control bg-main text-main border-line',
                'placeholder': 'Write your message...',
                'rows': 4,
                'id': 'message',
            }),
        }

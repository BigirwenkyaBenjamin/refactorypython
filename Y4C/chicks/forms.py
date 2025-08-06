from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Userprofile

class UserCreation(UserCreationForm):
    class Meta:
        model = Userprofile
        fields = ['username', 'email', 'phone', 'title', 'password1', 'password2', 'is_salesagent', 'is_manager']

        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'is_salesagent': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'is_manager': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        super(UserCreation, self).__init__(*args, **kwargs)
        for fieldname in ['password1', 'password2']:
            self.fields[fieldname].widget.attrs.update({'class': 'form-control'})

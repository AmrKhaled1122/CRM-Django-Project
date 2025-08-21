from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django.forms.widgets import PasswordInput, TextInput
from .models import record


# forms register user
class CreatUserForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']


#  login
class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=TextInput)
    password = forms.CharField(widget=PasswordInput)



class CreateRecordForm(forms.ModelForm):
    class Meta:
        model = record
        fields = ['first_name', 'last_name', 'phone', 'category', 'tall', 'weight', 'address']


class UpdateRecordForm(forms.ModelForm):
    class Meta:
        model = record
        fields = ['first_name', 'last_name', 'phone', 'category', 'tall', 'weight', 'address']


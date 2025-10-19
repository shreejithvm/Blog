from django import forms
from django.contrib.auth import get_user_model
User = get_user_model()
from .models import User
class UserRegisterForm(forms.ModelForm):
    class Meta:
        model=User
        fields=['username','email','password','usertype']

class UserLoginForm(forms.Form):
    username=forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'class':'form-control','type':'password'}))         
    options=(
        ('reader','reader'),
        ('writer','writer'),
    )       
    usertype=forms.ChoiceField(choices=options,widget=forms.Select(attrs={'class':'form-control'}))        

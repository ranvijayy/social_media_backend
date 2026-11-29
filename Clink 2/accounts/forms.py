from django.contrib.auth.forms import UserCreationForm,UserChangeForm
from django.contrib.auth.models import User
from django import forms
from . models import Profiles

class usercreate(UserCreationForm):
    email = forms.EmailField(required=True)
    class Meta:
        model = User
        fields = ['username','email','password1','password2']

    def clean_email(self):
        email = self.cleaned_data["email"]
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("email already exists")
        return email

class userchange(UserChangeForm):
    class Meta:
        model = User
        fields = ['username','email']
    def clean_username(self):
        username = self.cleaned_data["username"]

        if User.objects.filter(username__iexact=username).exclude(pk=self.instance.pk).exists():
            raise forms.ValidationError("This username is already taken")

        return username

class editProfile(forms.ModelForm):
     class Meta:
         model = Profiles
         fields = ['profile_photo','name','bio']

         


        


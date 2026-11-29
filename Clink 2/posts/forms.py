from django import forms
from . models import Posts

class postform(forms.ModelForm):
    class Meta:
        model = Posts
        fields = ['caption']

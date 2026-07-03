from django import forms

class ContactForm(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    number = forms.IntegerField()
    message  = forms.CharField()
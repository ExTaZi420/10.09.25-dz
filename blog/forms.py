from django import forms 

class RegistrationForm(forms.Form):
    name = forms.CharField(max_length=20)
    email = forms.EmailField(max_length=30)
    password = forms.PasswordInput()
    check_password = forms.PasswordInput()
    check = forms.CheckboxInput()
    
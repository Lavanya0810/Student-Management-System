from django import forms
from .models import Student
from datetime import date
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class StudentModelForm(forms.ModelForm):
    class Meta:
        model = Student

        fields = ["name","age","email","gender","date_of_birth","course","profile_image"]

        widgets = {
            'name':
            forms.TextInput(attrs={
                'placeholder':'enter your name'
            }),
            'age':
            forms.NumberInput(attrs={
                'placeholder':'enter your age'
            }),
            'email':forms.EmailInput(attrs={
                'placeholder':'enret your email'
            }),
            'date_of_birth':forms.DateInput(attrs={
                'type':'date'
            })
        }
        labels = {
            'name':'Student_name',
            'age':'Student_age',
            'email':'Email address',
            'date_of_birth':'Date of Birth'
        }

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name.replace(" ","").isalpha():
            raise forms.ValidationError("Name must be contain alphabets")
        return name

    def clean_email(self):
            email = self.cleaned_data.get('email')
            if email.endswith("@test.com"):
                raise forms.ValidationError("test.com mails are not allowed")
            return email
    
    def clean(self):
        cleaned_data = super().clean()
        dob = cleaned_data.get('date_of_birth')
        if dob and dob > date.today():
             raise forms.ValidationError("date should not be in the future")
        return cleaned_data

class StudentForm(forms.ModelForm):
     class Meta:
          model = Student
          fields = '__all__'

class RegisterForm(UserCreationForm):
     class Meta:
          model = User
          fields = ['username','email','password1','password2']
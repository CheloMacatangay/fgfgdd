from django import forms
from .models import Student_profile,instructors


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student_profile
        fields = ['student_id','first_name','last_name','gender','date_of_birth']

class InstructorForm(forms.ModelForm):
    class Meta:
        model = instructors
        fields = ['first_name','last_name','email','contact','subject']
        
def clean_email(self):
    email = self.cleaned_data.get('email')
    if not email.endswith('@gmail.com'):
        raise forms.ValidationError('Email must be a Gmail address')
    return email
    


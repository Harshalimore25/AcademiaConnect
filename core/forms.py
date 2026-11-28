
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import StudentProfile
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from .models import StudentProfile, CompanyProfile, Internship


class StudentRegistrationForm(UserCreationForm):

    first_name = forms.CharField(max_length=100)
    last_name = forms.CharField(max_length=100)
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=15)
    college = forms.CharField(max_length=150)

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'phone',
            'college',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email']

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "This email is already registered."
            )

        return email


def validate_resume_size(file):
    if file.size > 2 * 1024 * 1024:
        raise ValidationError("Resume must be smaller than 2 MB.")

class StudentProfileForm(forms.ModelForm):
    resume = forms.FileField(
        required=False,
        validators=[
            FileExtensionValidator(['pdf']),
            validate_resume_size
        ],
        widget=forms.ClearableFileInput(
            attrs={'accept': '.pdf,application/pdf'}
        )
    )

    class Meta:
        model = StudentProfile
        fields = ['phone', 'college', 'skills', 'resume']

        widgets = {
            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter phone number'
            }),
            'college': forms.TextInput(attrs={
                'placeholder': 'Enter college name'
            }),
            'skills': forms.Textarea(attrs={
                'placeholder': 'Python, HTML, CSS, JavaScript',
                'rows': 4
            }),
        }

    def clean_resume(self):
        resume = self.cleaned_data.get('resume')

        if resume:
            resume.seek(0)
            if resume.read(5) != b'%PDF-':
                raise ValidationError("Please upload a valid PDF file.")
            resume.seek(0)

        return resume
    
class CompanyRegistrationForm(UserCreationForm):
    company_name = forms.CharField(max_length=150, label="Company Name")
    company_email = forms.EmailField(label="Company Email")
    phone = forms.CharField(max_length=15, label="Contact Number")
    industry = forms.CharField(max_length=100, label="Industry Type")
    location = forms.CharField(max_length=150, label="Company Location")

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'password1', 'password2')

    def clean_company_email(self):
        email = self.cleaned_data['company_email']
        if CompanyProfile.objects.filter(company_email__iexact=email).exists():
            raise forms.ValidationError(
                "This company email is already registered."
            )
        return email
    
class CompanyProfileForm(forms.ModelForm):
    class Meta:
        model = CompanyProfile
        fields = [
            'company_name',
            'company_email',
            'phone',
            'industry',
            'location',
        ]

        widgets = {
            'company_name': forms.TextInput(attrs={
                'placeholder': 'Enter company name'
            }),
            'company_email': forms.EmailInput(attrs={
                'placeholder': 'Enter company email'
            }),
            'phone': forms.TextInput(attrs={
                'placeholder': 'Enter contact number'
            }),
            'industry': forms.TextInput(attrs={
                'placeholder': 'e.g. Information Technology'
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Enter company location'
            }),
        }

class InternshipForm(forms.ModelForm):
    class Meta:
        model = Internship
        fields = [
            'title',
            'description',
            'required_skills',
            'location',
            'duration',
            'stipend',
            'image',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': 'Enter internship title'
            }),
            'description': forms.Textarea(attrs={
                'placeholder': 'Describe the internship',
                'rows': 5
            }),
            'required_skills': forms.TextInput(attrs={
                'placeholder': 'Python, Django, HTML, CSS'
            }),
            'location': forms.TextInput(attrs={
                'placeholder': 'Enter internship location'
            }),
            'duration': forms.TextInput(attrs={
                'placeholder': 'e.g. 3 Months'
            }),
            'stipend': forms.TextInput(attrs={
                'placeholder': 'e.g. ₹5000 per month'
            }),
        }





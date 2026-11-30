
from django.db import models
from django.contrib.auth.models import User


class StudentProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    college = models.CharField(
        max_length=150,
        blank=True
    )

    skills = models.TextField(blank=True)
    resume = models.FileField(upload_to='resumes/', blank=True, null=True)

    def __str__(self):
        return self.user.username
    
class CompanyProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    company_name = models.CharField(max_length=150)

    company_email = models.EmailField()

    phone = models.CharField(max_length=15)

    industry = models.CharField(max_length=100)

    location = models.CharField(max_length=150)

    def __str__(self):
        return self.company_name
    
class Internship(models.Model):
    company = models.ForeignKey(
        CompanyProfile,
        on_delete=models.CASCADE,
        related_name='internships'
    )

    title = models.CharField(max_length=150)
    description = models.TextField()
    required_skills = models.CharField(max_length=250)
    location = models.CharField(max_length=150)
    duration = models.CharField(max_length=100)
    stipend = models.CharField(max_length=100, blank=True)
    image = models.ImageField(
        upload_to='internship_images/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    
class InternshipApplication(models.Model):

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    internship = models.ForeignKey(
        Internship,
        on_delete=models.CASCADE,
        related_name='applications'
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    status = models.CharField(
        max_length=30,
        default='Pending'
    )

    def __str__(self):
        return f"{self.student.user.username} - {self.internship.title}"


    
    




from django.contrib import admin
from .models import StudentProfile, CompanyProfile
@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = (
        'company_name',
        'company_email',
        'industry',
        'location'
    )

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'phone', 'college', 'skills')
    search_fields = ('user__username', 'college')
    


"""
URL configuration for academia_portal project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path
from core import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', views.home, name='home'),

    path(
        'student/register/',
        views.student_register,
        name='student_register'
    ),

    path(
        'student/login/',
        views.student_login,
        name='student_login'
    ),

    path(
        'student/dashboard/',
        views.student_dashboard,
        name='student_dashboard'
    ),

    path(
        'student/logout/',
        views.student_logout,
        name='student_logout'
    ),
    path('student/profile/', views.student_profile, name='student_profile'),
    path('company/register/', views.company_register, name='company_register'),
    path('company/login/', views.company_login, name='company_login'),
    path('company/dashboard/', views.company_dashboard, name='company_dashboard'),
    path('company/logout/', views.company_logout, name='company_logout'),
    path(
    'company/profile/edit/',
    views.company_profile_edit,
    name='company_profile_edit'
),
path('company/internship/create/', views.internship_create, name='internship_create'),
path(
    'internship/apply/<int:internship_id>/',
    views.apply_internship,
    name='apply_internship'
),
]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

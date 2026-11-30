from django.shortcuts import get_object_or_404
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from django.db import transaction
from .forms import StudentRegistrationForm, StudentProfileForm, CompanyRegistrationForm,CompanyProfileForm
from .models import StudentProfile, CompanyProfile, Internship, InternshipApplication
from .forms import StudentRegistrationForm, StudentProfileForm, CompanyRegistrationForm, CompanyProfileForm, InternshipForm

def company_register(request):
    if request.method == 'POST':
        form = CompanyRegistrationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                user = form.save(commit=False)
                user.email = form.cleaned_data['company_email']
                user.save()

                CompanyProfile.objects.create(
                    user=user,
                    company_name=form.cleaned_data['company_name'],
                    company_email=form.cleaned_data['company_email'],
                    phone=form.cleaned_data['phone'],
                    industry=form.cleaned_data['industry'],
                    location=form.cleaned_data['location']
                )

            messages.success(
                request,
                'Company registration successful!'
            )
            return redirect('company_register')

    else:
        form = CompanyRegistrationForm()

    return render(
        request,
        'company_register.html',
        {'form': form}
    )

@login_required(login_url='student_login')
def student_profile(request):

    if not hasattr(request.user, 'studentprofile'):
        return redirect('home')

    profile = request.user.studentprofile

    if request.method == 'POST':
        form = StudentProfileForm(
    request.POST,
    request.FILES,
    instance=profile
)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Profile updated successfully!'
            )
            return redirect('student_profile')

    else:
        form = StudentProfileForm(instance=profile)

    return render(
        request,
        'student_profile.html',
        {'form': form}
    )



def home(request):
    return render(request, 'home.html')


def student_register(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                user = form.save()

                StudentProfile.objects.create(
                    user=user,
                    phone=form.cleaned_data['phone'],
                    college=form.cleaned_data['college']
                )

            messages.success(
                request,
                "Registration successful! Please login."
            )

            return redirect('student_login')

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'student_register.html',
        {'form': form}
    )


def student_login(request):

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and hasattr(user, 'studentprofile'):
            login(request, user)
            return redirect('student_dashboard')

        messages.error(
            request,
            "Invalid student credentials."
        )

    return render(request, 'student_login.html')



@login_required(login_url='student_login')
def student_dashboard(request):

    if not hasattr(request.user, 'studentprofile'):
        return redirect('home')

    internships = Internship.objects.all().order_by('-created_at')

    return render(
        request,
        'student_dashboard.html',
        {
            'internships': internships
        }
    )



def student_logout(request):
    logout(request)
    return redirect('home')

@login_required(login_url='company_login')
def company_logout(request):
    if not hasattr(request.user, 'companyprofile'):
        return redirect('company_login')

    logout(request)
    return redirect('company_login')



@login_required(login_url='company_login')
def company_dashboard(request):
    if not hasattr(request.user, 'companyprofile'):
        messages.error(request, 'Company access only.')
        return redirect('company_login')

    company = request.user.companyprofile

    internships = Internship.objects.filter(company=company).order_by('-created_at')

    return render(request, 'company_dashboard.html', {
        'company': company,
        'internships': internships,
        'total_internships': internships.count()
    })



def company_login(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'companyprofile'):
            return redirect('company_dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None and hasattr(user, 'companyprofile'):
            login(request, user)
            return redirect('company_dashboard')
        else:
            messages.error(
                request,
                'Invalid company username or password.'
            )

    return render(request, 'company_login.html')

@login_required(login_url='company_login')
def company_profile_edit(request):
    if not hasattr(request.user, 'companyprofile'):
        return redirect('company_login')

    company = request.user.companyprofile

    if request.method == 'POST':
        form = CompanyProfileForm(
            request.POST,
            instance=company
        )

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Company profile updated successfully!'
            )
            return redirect('company_profile_edit')
    else:
        form = CompanyProfileForm(instance=company)

    return render(
        request,
        'company_profile_edit.html',
        {'form': form, 'company': company}
    )
@login_required(login_url='company_login')
def internship_create(request):

    if not hasattr(request.user, 'companyprofile'):
        messages.error(request, 'Company access only.')
        return redirect('company_login')

    company = request.user.companyprofile

    if request.method == 'POST':
        form = InternshipForm(request.POST, request.FILES)

        if form.is_valid():
            internship = form.save(commit=False)
            internship.company = company
            internship.save()

            messages.success(request, 'Internship posted successfully!')
            return redirect('company_dashboard')

    else:
        form = InternshipForm()

    return render(request, 'internship_create.html', {'form': form})

@login_required(login_url='student_login')
def apply_internship(request, internship_id):

    if not hasattr(request.user, 'studentprofile'):
        return redirect('student_login')

    if request.method == 'POST':

        internship = get_object_or_404(
            Internship,
            id=internship_id
        )

        student = request.user.studentprofile

        application, created = InternshipApplication.objects.get_or_create(
            student=student,
            internship=internship
        )

        if created:
            messages.success(request, 'Application submitted successfully!')
        else:
            messages.warning(request, 'You have already applied for this internship.')

    return redirect('student_dashboard')



# courses/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import CustomUserCreationForm
from .models import Course
from django.urls import reverse

def home_redirect(request):
    return redirect(reverse('courses:signup'))


def signup_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # login immediately
            login(request, user)
            # redirect based on role
            if user.role == user.STUDENT:
                return redirect('courses:student_dashboard')
            else:
                return redirect('courses:instructor_dashboard')
    else:
        form = CustomUserCreationForm()
    return render(request, 'courses/signup.html', {'form': form})


@login_required
def student_dashboard(request):
    try:
        profile = request.user.student_profile
    except Exception:
        # if user is not student, redirect
        return redirect('courses:signup')

    enrollments = profile.enrollments.select_related('course').all()
    return render(request, 'courses/student_dashboard.html', {'profile': profile, 'enrollments': enrollments})


@login_required
def instructor_dashboard(request):
    try:
        profile = request.user.instructor_profile
    except Exception:
        return redirect('courses:signup')

    courses = profile.courses.all()
    return render(request, 'courses/instructor_dashboard.html', {'profile': profile, 'courses': courses})

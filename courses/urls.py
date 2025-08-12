from django.urls import path
from . import views

app_name = 'courses'

urlpatterns = [
    path('', views.home_redirect, name='home'),  # root URL now works
    path('signup/', views.signup_view, name='signup'),
    path('student/dashboard/', views.student_dashboard, name='student_dashboard'),
    path('instructor/dashboard/', views.instructor_dashboard, name='instructor_dashboard'),
]

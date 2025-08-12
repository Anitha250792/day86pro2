from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, StudentProfile, InstructorProfile, Course, Enrollment, Progress

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )

admin.site.register(StudentProfile)
admin.site.register(InstructorProfile)
admin.site.register(Course)
admin.site.register(Enrollment)
admin.site.register(Progress)

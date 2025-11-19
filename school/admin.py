from django.contrib import admin
from .models import Instructor, Course, Student, Enrollment

@admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email')
    search_fields = ('first_name','last_name','email')

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code','title','instructor')
    search_fields = ('code','title')

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','email')
    search_fields = ('first_name','last_name','email')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student','course','date_enrolled','grade')
    list_filter = ('course',)

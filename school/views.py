from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from .models import Instructor, Course, Student, Enrollment
from .forms import InstructorForm, CourseForm, StudentForm, EnrollmentForm
import random

def home(request):
    instructors = Instructor.objects.all()[:5]
    courses = Course.objects.all()[:5]
    students = Student.objects.all()[:5]
    
    # Pasar los conteos totales para las estadísticas
    context = {
        'instructors': instructors,
        'courses': courses,
        'students': students,
        'instructors_count': Instructor.objects.count(),
        'courses_count': Course.objects.count(),
        'students_count': Student.objects.count(),
    }
    return render(request, 'school/home.html', context)
# Instructor CRUD
def instructor_list(request):
    instructors = Instructor.objects.all()
    return render(request, 'school/instructor_list.html', {'instructors': instructors})

def instructor_create(request):
    if request.method == 'POST':
        form = InstructorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('instructor_list')
    else:
        form = InstructorForm()
    return render(request, 'school/instructor_form.html', {'form': form})

def instructor_update(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    if request.method == 'POST':
        form = InstructorForm(request.POST, instance=instructor)
        if form.is_valid():
            form.save()
            return redirect('instructor_list')
    else:
        form = InstructorForm(instance=instructor)
    return render(request, 'school/instructor_form.html', {'form': form})

def instructor_delete(request, pk):
    instructor = get_object_or_404(Instructor, pk=pk)
    if request.method == 'POST':
        instructor.delete()
        return redirect('instructor_list')
    return render(request, 'school/instructor_confirm_delete.html', {'instructor': instructor})

# Student CRUD
def student_list(request):
    students = Student.objects.all()
    return render(request, 'school/student_list.html', {'students': students})

def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()
    return render(request, 'school/student_form.html', {'form': form})

def student_update(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)
    return render(request, 'school/student_form.html', {'form': form})

def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        return redirect('student_list')
    return render(request, 'school/student_confirm_delete.html', {'student': student})

# Course CRUD
def course_list(request):
    courses = Course.objects.select_related('instructor').all()
    return render(request, 'school/course_list.html', {'courses': courses})

def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm()
    return render(request, 'school/course_form.html', {'form': form})

def course_update(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            return redirect('course_list')
    else:
        form = CourseForm(instance=course)
    return render(request, 'school/course_form.html', {'form': form})

def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        return redirect('course_list')
    return render(request, 'school/course_confirm_delete.html', {'course': course})

# Enrollment CRUD
def enrollment_list(request):
    enrollments = Enrollment.objects.select_related('student','course').all()
    return render(request, 'school/enrollment_list.html', {'enrollments': enrollments})

def enrollment_create(request):
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('enrollment_list')
    else:
        form = EnrollmentForm()
    return render(request, 'school/enrollment_form.html', {'form': form})

def enrollment_delete(request, pk):
    enrollment = get_object_or_404(Enrollment, pk=pk)
    if request.method == 'POST':
        enrollment.delete()
        return redirect('enrollment_list')
    return render(request, 'school/enrollment_confirm_delete.html', {'enrollment': enrollment})

# Ejemplo uso de while: generar estudiantes de prueba
def generate_dummy_students(request):
    count = 0
    created = 0
    while count < 5:
        count += 1
        email = f"student{random.randint(1000,9999)}@example.com"
        if not Student.objects.filter(email=email).exists():
            Student.objects.create(first_name=f"Test{count}", last_name="Student", email=email)
            created += 1
    return HttpResponse(f"Generados {created} estudiantes de prueba.")

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    # Instructors
    path('instructores/', views.instructor_list, name='instructor_list'),
    path('instructores/nuevo/', views.instructor_create, name='instructor_create'),
    path('instructores/<int:pk>/editar/', views.instructor_update, name='instructor_update'),
    path('instructores/<int:pk>/eliminar/', views.instructor_delete, name='instructor_delete'),

    # Students
    path('estudiantes/', views.student_list, name='student_list'),
    path('estudiantes/nuevo/', views.student_create, name='student_create'),
    path('estudiantes/<int:pk>/editar/', views.student_update, name='student_update'),
    path('estudiantes/<int:pk>/eliminar/', views.student_delete, name='student_delete'),

    # Courses
    path('cursos/', views.course_list, name='course_list'),
    path('cursos/nuevo/', views.course_create, name='course_create'),
    path('cursos/<int:pk>/editar/', views.course_update, name='course_update'),
    path('cursos/<int:pk>/eliminar/', views.course_delete, name='course_delete'),

    # Enrollments
    path('matriculas/', views.enrollment_list, name='enrollment_list'),
    path('matriculas/nuevo/', views.enrollment_create, name='enrollment_create'),
    path('matriculas/<int:pk>/eliminar/', views.enrollment_delete, name='enrollment_delete'),

    # Aux
    path('generate_dummy_students/', views.generate_dummy_students, name='generate_dummy_students'),
]

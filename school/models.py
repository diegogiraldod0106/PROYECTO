from django.db import models

class Instructor(models.Model):
    first_name = models.CharField("Nombre", max_length=50)
    last_name = models.CharField("Apellido", max_length=50)
    email = models.EmailField("Email", unique=True)
    bio = models.TextField("Biografía", blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Course(models.Model):
    code = models.CharField("Código", max_length=10, unique=True)
    title = models.CharField("Título", max_length=100)
    description = models.TextField("Descripción", blank=True)
    instructor = models.ForeignKey(Instructor, on_delete=models.SET_NULL, null=True, related_name='courses')

    def __str__(self):
        return f"{self.code} - {self.title}"


class Student(models.Model):
    first_name = models.CharField("Nombre", max_length=50)
    last_name = models.CharField("Apellido", max_length=50)
    email = models.EmailField("Email", unique=True)
    birth_date = models.DateField("Fecha de nacimiento", null=True, blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    date_enrolled = models.DateField("Fecha de matrícula", auto_now_add=True)
    grade = models.DecimalField("Nota", max_digits=4, decimal_places=2, null=True, blank=True)

    class Meta:
        unique_together = ('student', 'course')
        verbose_name = "Matrícula"
        verbose_name_plural = "Matrículas"

    def __str__(self):
        return f"{self.student} → {self.course}"

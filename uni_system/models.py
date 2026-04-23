from django.db import models


class Student(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    matriculation_id = models.CharField(max_length=100)


class Professor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)


class Semester(models.Model):
    name = models.CharField(max_length=100)


class Course(models.Model):
    title = models.CharField(max_length=100)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    semester = models.ForeignKey(Semester, on_delete=models.CASCADE)
    students = models.ManyToManyField(Student)


class CourseDescription(models.Model):
    description = models.TextField()
    course = models.OneToOneField(Course, on_delete=models.CASCADE)


class StudentIdCard(models.Model):
    id_number = models.CharField(max_length=20)
    valid_until = models.DateField()
    student = models.OneToOneField(Student, on_delete=models.CASCADE)

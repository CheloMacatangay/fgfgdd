from django.db import models

# Create your models here.

class Student_profile(models.Model):
    student_id = models.CharField(max_length=100)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=100)
    date_of_birth = models.DateField()

    def __str__(self):
        return f"{self.student_id}"

class schedule (models.Model):
    day_and_time =  models.CharField(max_length=150)
    instructor_name = models.CharField(max_length=150)
    subject = models.CharField(max_length=150)
    room_number = models.CharField(max_length=150)
    academic_year = models.CharField()

    def __str__(self):
        return f"{self.day_and_time}"    

class courses(models.Model):
    dept_name = models.CharField(max_length=150)
    units =  models.IntegerField()
    course_id =  models.CharField(max_length=150)
    dept_head = models.CharField(max_length=150)
    prof = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.dept_name}" 

class subject (models.Model):
    name_sub =models.CharField(max_length=150)
    schedule = models.CharField(max_length=150)
    instructor = models.CharField(max_length=150)
    units = models.IntegerField()
    sem = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.name_sub}"     

class instructors (models.Model):
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email= models.EmailField()
    contact = models.CharField(max_length=100)
    subject = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.first_name}"   
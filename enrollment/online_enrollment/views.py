from django.shortcuts import render
from django.http import HttpResponse
from .models import Student_profile,  schedule, subject, instructors, courses
from .forms import StudentForm
from .forms import InstructorForm




def student_list(request):
    students = Student_profile.objects.all()

    return render(request,'student_list.html',{'students':students})

def schedule_list(request):
    schedules = schedule.objects.all()

    return render(request, 'schedule_list.html',{'schedules':schedules})

def subject_list(request):
    subjects = subject.objects.all()

    return render(request, 'subject_list.html',{'subjects':subjects})

def instructor_list(request):
    instructor = instructors.objects.all()

    return render(request, 'instructor_list.html',{'instructor':instructor})


def course_list(request):
    course = courses.objects.all()

    return render(request, 'course_list.html',{'course':course})

def enroll_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'students/success.html')
        
    else:
        form = StudentForm()
    return render(request,'students/enroll.html',{'form':form})

def enroll_instructor(request):
    if request.method == 'POST':
        form = InstructorForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'instructor/success.html')
        
    else:
        form = InstructorForm()
    return render(request,'instructor/enroll.html',{'form':form})
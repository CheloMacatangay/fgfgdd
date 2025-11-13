from django.urls import path
from . import views

urlpatterns=[
    path('students/',views.student_list, name='student_list'),
    path('schedules/',views.schedule_list, name='schedule_list'),
    path('subjects/',views.subject_list, name='subject_list'),
    path('instructors/',views.instructor_list, name='instructor_list'),
    path('courses/',views.course_list, name='course_list'),
    path('enroll/', views.enroll_student, name='enroll_student'),
    path('instructor_try/', views.enroll_instructor, name='enroll_instructor'),
]
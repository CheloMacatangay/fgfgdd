from django.contrib import admin
from .models import Student_profile, schedule, courses, subject, instructors

# Register your models here.
admin.site.register(Student_profile)
admin.site.register(schedule)
admin.site.register(courses)
admin.site.register(subject)
admin.site.register(instructors)

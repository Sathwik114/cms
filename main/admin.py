from django.contrib import admin

# Register your models here.
from .models import Student, Faculty, Course, Department, Assignment, Announcement, Submission, Material, Attendance, StudentDiscussion, FacultyDiscussion, Quiz, Question, StudentAnswer

admin.site.register(Student)
admin.site.register(Faculty)
admin.site.register(Course)
admin.site.register(Department)
admin.site.register(Assignment)
admin.site.register(Announcement)
admin.site.register(Submission)
admin.site.register(Material)
admin.site.register(Attendance)
admin.site.register(StudentDiscussion)
admin.site.register(FacultyDiscussion)
admin.site.register(Quiz)
admin.site.register(Question)
admin.site.register(StudentAnswer)

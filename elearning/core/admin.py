from django.contrib import admin
from .models import User,Lesson,LessonProgress,Quiz,QuizSubmission,Course,Enrollment
# Register your models here.

admin.site.register(User)
admin.site.register(Lesson)
admin.site.register(LessonProgress)
admin.site.register(Quiz)
admin.site.register(QuizSubmission)
admin.site.register(Course)
admin.site.register(Enrollment)
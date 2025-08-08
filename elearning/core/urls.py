from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    UserViewSet,
    CourseViewSet,
    LessonViewSet,
    EnrollmentViewSet,
    QuizViewSet,
    QuizSubmissionViewSet,
    LessonProgressViewSet,
)

router = DefaultRouter()
router.register(r'users', UserViewSet, basename='user')
router.register(r'courses', CourseViewSet, basename='course')
router.register(r'lessons', LessonViewSet, basename='lesson')
router.register(r'enrollments', EnrollmentViewSet, basename='enrollment')
router.register(r'quizzes', QuizViewSet, basename='quiz')
router.register(r'submissions', QuizSubmissionViewSet, basename='quizsubmission')
router.register(r'progress', LessonProgressViewSet, basename='lessonprogress')

urlpatterns = [
    path('', include(router.urls)),
]

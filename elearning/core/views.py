from rest_framework import viewsets, permissions
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action

from .models import (
    User, Course, Lesson, Enrollment,
    Quiz, QuizSubmission, LessonProgress
)
from .serializers import (
    UserSerializer, CourseSerializer, LessonSerializer,
    EnrollmentSerializer, QuizSerializer, QuizSubmissionSerializer,
    LessonProgressSerializer
)


class UserViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


#---------------------------
# Course View set
#---------------------------

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Automatically assign the instructor as the logged-in user (if instructor)
        if self.request.user.is_instructor():
            serializer.save(instructor=self.request.user)
        else:
            raise PermissionError("Only instructors can create courses.")

    def get_queryset(self):
        user = self.request.user
        if user.is_instructor():
            return Course.objects.filter(instructor=user)
        elif user.is_student():
            return Course.objects.filter(enrollments__student=user)
        return Course.objects.all()


#---------------------------
# Lesson View set
#---------------------------

class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.all()
    serializer_class = LessonSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_instructor():
            return Lesson.objects.filter(course__instructor=user)
        elif user.is_student():
            return Lesson.objects.filter(course__enrollments__student=user)
        return Lesson.objects.none()


#---------------------------
# Enrollment View set
#---------------------------

class EnrollmentViewSet(viewsets.ModelViewSet):
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Automatically set the student as the logged-in user
        serializer.save(student=self.request.user)

    def get_queryset(self):
        user = self.request.user
        if user.is_student():
            return Enrollment.objects.filter(student=user)
        elif user.is_instructor():
            return Enrollment.objects.filter(course__instructor=user)
        return Enrollment.objects.none()


#---------------------------
# Quiz View set
#---------------------------

class QuizViewSet(viewsets.ModelViewSet):
    queryset = Quiz.objects.all()
    serializer_class = QuizSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_instructor():
            return Quiz.objects.filter(lesson__course__instructor=user)
        elif user.is_student():
            return Quiz.objects.filter(lesson__course__enrollments__student=user)
        return Quiz.objects.none()


#---------------------------
# Quiz submission View set
#---------------------------

class QuizSubmissionViewSet(viewsets.ModelViewSet):
    queryset = QuizSubmission.objects.all()
    serializer_class = QuizSubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # Set the logged-in student and check correctness
        serializer.save(student=self.request.user)

    def get_queryset(self):
        return QuizSubmission.objects.filter(student=self.request.user)


#---------------------------
# Lesson Progress View set
#---------------------------

class LessonProgressViewSet(viewsets.ModelViewSet):
    queryset = LessonProgress.objects.all()
    serializer_class = LessonProgressSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.is_student():
            return LessonProgress.objects.filter(enrollment__student=user)
        elif user.is_instructor():
            return LessonProgress.objects.filter(enrollment__course__instructor=user)
        return LessonProgress.objects.none()

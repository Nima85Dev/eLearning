from rest_framework import serializers
from .models import (
    User, Course, Lesson, Enrollment,
    Quiz, QuizSubmission, LessonProgress
)


# ------------------------
# User Serializer
# ------------------------
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'role']


# ------------------------
# Course Serializer
# ------------------------
class CourseSerializer(serializers.ModelSerializer):
    instructor = UserSerializer(read_only=True)  # Only show, not allow changes
    instructor_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role=User.Role.INSTRUCTOR),
        write_only=True, source='instructor'
    )

    class Meta:
        model = Course
        fields = [
            'id', 'title', 'description', 'is_published', 'created_at',
            'instructor', 'instructor_id'
        ]
        read_only_fields = ['id', 'created_at']


# ------------------------
# Lesson Serializer
# ------------------------
class LessonSerializer(serializers.ModelSerializer):
    course = serializers.PrimaryKeyRelatedField(queryset=Course.objects.all())

    class Meta:
        model = Lesson
        fields = ['id', 'title', 'content', 'order', 'video_url', 'course']


# ------------------------
# Enrollment Serializer
# ------------------------
class EnrollmentSerializer(serializers.ModelSerializer):
    student = UserSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role=User.Role.STUDENT),
        source='student', write_only=True
    )
    course = CourseSerializer(read_only=True)
    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source='course', write_only=True
    )

    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'student_id', 'course', 'course_id', 'enrolled_at', 'progress']
        read_only_fields = ['id', 'enrolled_at', 'progress']


# ------------------------
# Quiz Serializer
# ------------------------
class QuizSerializer(serializers.ModelSerializer):
    lesson = serializers.PrimaryKeyRelatedField(queryset=Lesson.objects.all())

    class Meta:
        model = Quiz
        fields = [
            'id', 'lesson', 'question',
            'option1', 'option2', 'option3', 'option4', 'correct_option'
        ]


# ------------------------
# Quiz Submission Serializer
# ------------------------
class QuizSubmissionSerializer(serializers.ModelSerializer):
    student = UserSerializer(read_only=True)
    student_id = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.filter(role=User.Role.STUDENT),
        source='student', write_only=True
    )
    quiz = QuizSerializer(read_only=True)
    quiz_id = serializers.PrimaryKeyRelatedField(
        queryset=Quiz.objects.all(),
        source='quiz', write_only=True
    )

    class Meta:
        model = QuizSubmission
        fields = [
            'id', 'student', 'student_id', 'quiz', 'quiz_id',
            'selected_option', 'is_correct', 'submitted_at'
        ]
        read_only_fields = ['id', 'is_correct', 'submitted_at']


# ------------------------
# Lesson Progress Serializer
# ------------------------
class LessonProgressSerializer(serializers.ModelSerializer):
    enrollment = EnrollmentSerializer(read_only=True)
    enrollment_id = serializers.PrimaryKeyRelatedField(
        queryset=Enrollment.objects.all(),
        source='enrollment', write_only=True
    )
    lesson = LessonSerializer(read_only=True)
    lesson_id = serializers.PrimaryKeyRelatedField(
        queryset=Lesson.objects.all(),
        source='lesson', write_only=True
    )

    class Meta:
        model = LessonProgress
        fields = [
            'id', 'enrollment', 'enrollment_id', 'lesson', 'lesson_id',
            'completed', 'completed_at'
        ]
        read_only_fields = ['id', 'completed_at']

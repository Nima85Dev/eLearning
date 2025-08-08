
E-Learning Management System

1- Project Overview

This is a full-featured e-learning platform built with Django and Django REST Framework. It supports multiple roles (student, instructor, admin), course creation and enrollment, lesson management, quizzes, and tracking user progress. The API is secured with JWT authentication using `djangorestframework-simplejwt`.

2- Features

    - Role-based authentication (Student, Instructor, Admin)
    - JWT token-based API authentication
    - Course and Lesson management by instructors
    - Student enrollment and lesson progress tracking
    - Quizzes per lesson with automatic scoring
    - View quiz submission history
    - RESTful API structure for easy integration with frontend/mobile

3- Technologies Used

    - Backend: Django 5, Django REST Framework
    - Authentication: Simple JWT
    - Database: PostgreSQL
    - Testing: Postman / cURL
    - Others: SQLite for dev (configurable to PostgreSQL), Django Admin

4- API Testing (Postman or cURL)

    You can use **Postman** or any HTTP client to test the API.

5- Installation Instructions
        Install all the dependencies in the Requirements.txt (pip install -r requirements.txt)
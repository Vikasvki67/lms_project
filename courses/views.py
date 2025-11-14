"""
Views for the courses app.
"""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import IntegrityError
from .models import Course, Enrollment
from .forms import SignUpForm, EnrollmentForm


def home(request):
    """Home page view."""
    total_courses = Course.objects.count()
    total_enrollments = Enrollment.objects.count()
    total_students = User.objects.count()
    
    context = {
        'total_courses': total_courses,
        'total_enrollments': total_enrollments,
        'total_students': total_students,
    }
    return render(request, 'courses/home.html', context)


def signup(request):
    """User signup view."""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password1')
            user = authenticate(username=username, password=password)
            login(request, user)
            messages.success(request, 'Account created successfully!')
            return redirect('home')
    else:
        form = SignUpForm()
    
    return render(request, 'courses/signup.html', {'form': form})


def course_list(request):
    """Display list of all courses."""
    courses = Course.objects.all()
    
    # Filter by department
    department = request.GET.get('department')
    if department:
        courses = courses.filter(department=department)
    
    context = {
        'courses': courses,
        'departments': Course.DEPARTMENT_CHOICES,
    }
    return render(request, 'courses/course_list.html', context)


def course_detail(request, pk):
    """Display course details."""
    course = get_object_or_404(Course, pk=pk)
    enrollments = course.enrollment_set.all()
    user_enrolled = False
    
    if request.user.is_authenticated:
        user_enrolled = Enrollment.objects.filter(
            student=request.user,
            course=course
        ).exists()
    
    context = {
        'course': course,
        'enrollments': enrollments,
        'user_enrolled': user_enrolled,
        'available_seats': course.capacity - course.enrollment_count(),
    }
    return render(request, 'courses/course_detail.html', context)


@login_required(login_url='login')
def enroll(request):
    """Enrollment form view."""
    if request.method == 'POST':
        form = EnrollmentForm(request.POST)
        if form.is_valid():
            try:
                enrollment = form.save(commit=False)
                enrollment.student = request.user
                enrollment.save()
                messages.success(request, 'Enrolled successfully! Waiting for approval.')
                return redirect('my_enrollments')
            except IntegrityError:
                messages.error(request, 'You are already enrolled in this course.')
    else:
        form = EnrollmentForm()
    
    context = {
        'form': form,
    }
    return render(request, 'courses/enroll.html', context)


@login_required(login_url='login')
def enrollment_detail(request, pk):
    """Display enrollment details."""
    enrollment = get_object_or_404(Enrollment, pk=pk)
    
    # Check if user is the student or admin
    if request.user != enrollment.student and not request.user.is_staff:
        messages.error(request, 'You do not have permission to view this enrollment.')
        return redirect('home')
    
    context = {
        'enrollment': enrollment,
    }
    return render(request, 'courses/enrollment_detail.html', context)


@login_required(login_url='login')
def my_enrollments(request):
    """Display student's enrollments."""
    enrollments = Enrollment.objects.filter(student=request.user)
    
    context = {
        'enrollments': enrollments,
    }
    return render(request, 'courses/my_enrollments.html', context)

"""
Admin configuration for the courses app.
"""
from django.contrib import admin
from .models import Course, Enrollment


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """Admin for Course model."""
    list_display = ('code', 'name', 'department', 'instructor', 'capacity', 'enrollment_count')
    list_filter = ('department', 'created_at')
    search_fields = ('code', 'name', 'instructor')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    """Admin for Enrollment model."""
    list_display = ('student_name', 'course', 'semester', 'department', 'status', 'enrolled_at')
    list_filter = ('status', 'semester', 'department', 'enrolled_at')
    search_fields = ('student_name', 'course__code', 'student__username')
    readonly_fields = ('enrolled_at', 'updated_at')
    actions = ['approve_enrollment', 'reject_enrollment']
    
    def approve_enrollment(self, request, queryset):
        """Action to approve enrollments."""
        updated = queryset.update(status='approved')
        self.message_user(request, f'{updated} enrollment(s) approved.')
    approve_enrollment.short_description = 'Approve selected enrollments'
    
    def reject_enrollment(self, request, queryset):
        """Action to reject enrollments."""
        updated = queryset.update(status='rejected')
        self.message_user(request, f'{updated} enrollment(s) rejected.')
    reject_enrollment.short_description = 'Reject selected enrollments'

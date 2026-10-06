from django.contrib import admin
from careers.models import JobOpening, JobApplication

@admin.register(JobOpening)
class JobOpeningAdmin(admin.ModelAdmin):
    list_display = ['title', 'department', 'employment_type', 'is_active', 'created_at']
    list_filter = ['department', 'employment_type', 'is_active']
    prepopulated_fields = {'slug': ('title',)}

@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'job_opening', 'email', 'phone', 'status', 'applied_at']
    list_filter = ['status', 'applied_at', 'job_opening']
    readonly_fields = ['applied_at']

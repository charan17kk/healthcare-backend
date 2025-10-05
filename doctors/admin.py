from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'phone', 'specialization', 'years_of_experience', 'city', 'is_verified', 'is_active']
    list_filter = ['specialization', 'gender', 'is_verified', 'is_active', 'created_at']
    search_fields = ['first_name', 'last_name', 'email', 'phone', 'medical_license_number']
    readonly_fields = ['created_at', 'updated_at', 'age']
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone', 'date_of_birth', 'gender')
        }),
        ('Professional Information', {
            'fields': ('medical_license_number', 'specialization', 'sub_specialization', 'years_of_experience', 'qualifications')
        }),
        ('Clinic Information', {
            'fields': ('clinic_name', 'clinic_address', 'city', 'state', 'zip_code', 'country')
        }),
        ('Availability & Fees', {
            'fields': ('consultation_fee', 'available_days', 'available_hours')
        }),
        ('Additional Information', {
            'fields': ('bio', 'languages_spoken')
        }),
        ('System Information', {
            'fields': ('created_by', 'created_at', 'updated_at', 'is_active', 'is_verified'),
            'classes': ('collapse',)
        }),
    )
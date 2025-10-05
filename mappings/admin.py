from django.contrib import admin
from .models import PatientDoctorMapping


@admin.register(PatientDoctorMapping)
class PatientDoctorMappingAdmin(admin.ModelAdmin):
    list_display = ['patient', 'doctor', 'status', 'priority', 'assigned_date', 'appointment_date', 'assigned_by', 'is_active']
    list_filter = ['status', 'priority', 'assigned_date', 'appointment_date', 'is_active']
    search_fields = ['patient__first_name', 'patient__last_name', 'doctor__first_name', 'doctor__last_name']
    readonly_fields = ['assigned_date', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Mapping Information', {
            'fields': ('patient', 'doctor', 'assigned_by', 'assigned_date')
        }),
        ('Status and Priority', {
            'fields': ('status', 'priority')
        }),
        ('Assignment Details', {
            'fields': ('reason_for_assignment', 'notes')
        }),
        ('Appointment Information', {
            'fields': ('appointment_date', 'appointment_type')
        }),
        ('System Information', {
            'fields': ('created_at', 'updated_at', 'is_active'),
            'classes': ('collapse',)
        }),
    )

from django.db import models
from django.contrib.auth.models import User
from patients.models import Patient
from doctors.models import Doctor


class PatientDoctorMapping(models.Model):
    STATUS_CHOICES = [
        ('ACTIVE', 'Active'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('ON_HOLD', 'On Hold'),
    ]
    
    PRIORITY_CHOICES = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
        ('URGENT', 'Urgent'),
    ]
    
    # Core mapping
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_mappings')
    
    # Assignment details
    assigned_date = models.DateTimeField(auto_now_add=True)
    assigned_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mappings_created')
    
    # Status and priority
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ACTIVE')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
    
    # Additional information
    reason_for_assignment = models.TextField(blank=True, null=True, help_text="Reason for assigning this doctor to patient")
    notes = models.TextField(blank=True, null=True, help_text="Additional notes about the assignment")
    
    # Appointment details (optional)
    appointment_date = models.DateTimeField(blank=True, null=True)
    appointment_type = models.CharField(max_length=50, blank=True, null=True, help_text="e.g., Consultation, Follow-up, Emergency")
    
    # System fields
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Patient-Doctor Mapping'
        verbose_name_plural = 'Patient-Doctor Mappings'
        unique_together = ['patient', 'doctor', 'is_active']  # Prevent duplicate active mappings
    
    def __str__(self):
        return f"{self.patient.full_name} -> {self.doctor.full_name} ({self.get_status_display()})"
    
    def save(self, *args, **kwargs):
        # Ensure only one active mapping per patient-doctor pair
        if self.is_active:
            PatientDoctorMapping.objects.filter(
                patient=self.patient,
                doctor=self.doctor,
                is_active=True
            ).exclude(pk=self.pk).update(is_active=False)
        
        super().save(*args, **kwargs)

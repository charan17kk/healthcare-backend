from rest_framework import serializers
from .models import PatientDoctorMapping
from patients.models import Patient
from doctors.models import Doctor
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorListSerializer


class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorListSerializer(source='doctor', read_only=True)
    assigned_by_username = serializers.CharField(source='assigned_by.username', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_details', 'doctor_details',
            'assigned_date', 'assigned_by_username', 'status', 'status_display',
            'priority', 'priority_display', 'reason_for_assignment', 'notes',
            'appointment_date', 'appointment_type', 'created_at', 'updated_at', 'is_active'
        ]
        read_only_fields = ['id', 'assigned_date', 'assigned_by_username', 'created_at', 'updated_at']
    
    def validate(self, attrs):
        patient = attrs.get('patient')
        doctor = attrs.get('doctor')
        
        # Check if patient exists and is active
        if patient and not patient.is_active:
            raise serializers.ValidationError("Cannot assign doctor to inactive patient.")
        
        # Check if doctor exists and is active
        if doctor and not doctor.is_active:
            raise serializers.ValidationError("Cannot assign inactive doctor to patient.")
        
        # Check if mapping already exists (for create operations)
        if not self.instance and patient and doctor:
            existing_mapping = PatientDoctorMapping.objects.filter(
                patient=patient,
                doctor=doctor,
                is_active=True
            ).exists()
            
            if existing_mapping:
                raise serializers.ValidationError("This patient is already assigned to this doctor.")
        
        return attrs
    
    def validate_patient(self, value):
        # Ensure the patient belongs to the requesting user
        request = self.context.get('request')
        if request and hasattr(request, 'user'):
            if value.created_by != request.user:
                raise serializers.ValidationError("You can only assign doctors to your own patients.")
        return value


class PatientDoctorMappingCreateSerializer(PatientDoctorMappingSerializer):
    """Serializer for creating patient-doctor mappings"""
    
    def create(self, validated_data):
        # Set the assigned_by field to the current user
        validated_data['assigned_by'] = self.context['request'].user
        return super().create(validated_data)


class PatientDoctorMappingListSerializer(serializers.ModelSerializer):
    """Simplified serializer for listing mappings"""
    patient_name = serializers.CharField(source='patient.full_name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.full_name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.get_specialization_display', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    priority_display = serializers.CharField(source='get_priority_display', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_name', 'doctor_name',
            'doctor_specialization', 'assigned_date', 'status', 'status_display',
            'priority', 'priority_display', 'appointment_date', 'appointment_type'
        ]

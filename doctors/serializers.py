from rest_framework import serializers
from .models import Doctor


class DoctorSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    age = serializers.ReadOnlyField()
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    specialization_display = serializers.CharField(source='get_specialization_display', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'email', 'phone',
            'date_of_birth', 'age', 'gender', 'medical_license_number',
            'specialization', 'specialization_display', 'sub_specialization',
            'years_of_experience', 'qualifications', 'clinic_name', 'clinic_address',
            'city', 'state', 'zip_code', 'country', 'consultation_fee',
            'available_days', 'available_hours', 'bio', 'languages_spoken',
            'created_by_username', 'created_at', 'updated_at', 'is_active', 'is_verified'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'created_by_username']
    
    def validate_email(self, value):
        # Check if email is unique for active doctors
        queryset = Doctor.objects.filter(email=value, is_active=True)
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("A doctor with this email already exists.")
        return value
    
    def validate_medical_license_number(self, value):
        # Check if medical license number is unique for active doctors
        queryset = Doctor.objects.filter(medical_license_number=value, is_active=True)
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("A doctor with this medical license number already exists.")
        return value
    
    def validate_phone(self, value):
        # Basic phone validation
        if not value.replace('+', '').replace('-', '').replace(' ', '').replace('(', '').replace(')', '').isdigit():
            raise serializers.ValidationError("Phone number must contain only digits, spaces, hyphens, parentheses, and plus sign.")
        return value
    
    def validate_years_of_experience(self, value):
        if value < 0:
            raise serializers.ValidationError("Years of experience cannot be negative.")
        if value > 70:
            raise serializers.ValidationError("Years of experience seems unrealistic.")
        return value
    
    def validate_consultation_fee(self, value):
        if value is not None and value < 0:
            raise serializers.ValidationError("Consultation fee cannot be negative.")
        return value


class DoctorCreateSerializer(DoctorSerializer):
    """Serializer for creating doctors"""
    
    def create(self, validated_data):
        # Set the created_by field to the current user
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class DoctorUpdateSerializer(DoctorSerializer):
    """Serializer for updating doctors - makes some fields optional"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make fields optional for updates
        for field_name, field in self.fields.items():
            if field_name not in ['id', 'created_at', 'updated_at', 'created_by_username']:
                field.required = False


class DoctorListSerializer(serializers.ModelSerializer):
    """Simplified serializer for listing doctors"""
    full_name = serializers.ReadOnlyField()
    specialization_display = serializers.CharField(source='get_specialization_display', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'full_name', 'email', 'phone', 'specialization',
            'specialization_display', 'sub_specialization', 'years_of_experience',
            'clinic_name', 'city', 'state', 'consultation_fee',
            'available_days', 'available_hours', 'is_verified'
        ]
from rest_framework import serializers
from .models import Patient


class PatientSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    age = serializers.ReadOnlyField()
    created_by_username = serializers.CharField(source='created_by.username', read_only=True)
    
    class Meta:
        model = Patient
        fields = [
            'id', 'first_name', 'last_name', 'full_name', 'email', 'phone',
            'date_of_birth', 'age', 'gender', 'blood_group', 'allergies',
            'medical_history', 'current_medications', 'address', 'city',
            'state', 'zip_code', 'country', 'emergency_contact_name',
            'emergency_contact_phone', 'emergency_contact_relation',
            'created_by_username', 'created_at', 'updated_at', 'is_active'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'created_by_username']
    
    def validate_email(self, value):
        # Check if email is unique for active patients
        queryset = Patient.objects.filter(email=value, is_active=True)
        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)
        if queryset.exists():
            raise serializers.ValidationError("A patient with this email already exists.")
        return value
    
    def validate_phone(self, value):
        # Basic phone validation
        if not value.replace('+', '').replace('-', '').replace(' ', '').replace('(', '').replace(')', '').isdigit():
            raise serializers.ValidationError("Phone number must contain only digits, spaces, hyphens, parentheses, and plus sign.")
        return value


class PatientCreateSerializer(PatientSerializer):
    """Serializer for creating patients"""
    
    def create(self, validated_data):
        # Set the created_by field to the current user
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)


class PatientUpdateSerializer(PatientSerializer):
    """Serializer for updating patients - makes some fields optional"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make fields optional for updates
        for field_name, field in self.fields.items():
            if field_name not in ['id', 'created_at', 'updated_at', 'created_by_username']:
                field.required = False
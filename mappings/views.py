from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import PatientDoctorMapping
from patients.models import Patient
from doctors.models import Doctor
from .serializers import (
    PatientDoctorMappingSerializer, 
    PatientDoctorMappingCreateSerializer,
    PatientDoctorMappingListSerializer
)


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def mapping_list_create(request):
    """
    GET /api/mappings/ - Retrieve all patient-doctor mappings
    POST /api/mappings/ - Assign a doctor to a patient
    """
    if request.method == 'GET':
        try:
            # Get mappings for patients created by the authenticated user
            mappings = PatientDoctorMapping.objects.filter(
                patient__created_by=request.user,
                is_active=True
            )
            
            # Filter by status if provided
            status_filter = request.GET.get('status')
            if status_filter:
                mappings = mappings.filter(status=status_filter)
            
            # Filter by priority if provided
            priority_filter = request.GET.get('priority')
            if priority_filter:
                mappings = mappings.filter(priority=priority_filter)
            
            # Filter by doctor specialization if provided
            specialization = request.GET.get('specialization')
            if specialization:
                mappings = mappings.filter(doctor__specialization=specialization)
            
            serializer = PatientDoctorMappingListSerializer(mappings, many=True)
            
            return Response({
                'message': 'Mappings retrieved successfully',
                'count': mappings.count(),
                'mappings': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'POST':
        try:
            serializer = PatientDoctorMappingCreateSerializer(data=request.data, context={'request': request})
            if serializer.is_valid():
                mapping = serializer.save()
                return Response({
                    'message': 'Doctor assigned to patient successfully',
                    'mapping': PatientDoctorMappingSerializer(mapping).data
                }, status=status.HTTP_201_CREATED)
            
            return Response({
                'error': 'Validation failed',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(['GET', 'DELETE'])
@permission_classes([IsAuthenticated])
def mapping_detail(request, id):
    """
    GET /api/mappings/<patient_id>/ - Get all doctors assigned to a specific patient
    DELETE /api/mappings/<id>/ - Remove a doctor from a patient
    
    Note: This endpoint serves dual purpose based on context
    - If the id represents a patient_id, it returns all doctors for that patient
    - If the id represents a mapping_id with DELETE method, it deletes that mapping
    """
    if request.method == 'GET':
        try:
            # Try to find as patient first
            try:
                patient = get_object_or_404(
                    Patient, 
                    id=id, 
                    created_by=request.user, 
                    is_active=True
                )
                
                mappings = PatientDoctorMapping.objects.filter(
                    patient=patient,
                    is_active=True
                )
                
                # Filter by status if provided
                status_filter = request.GET.get('status')
                if status_filter:
                    mappings = mappings.filter(status=status_filter)
                
                serializer = PatientDoctorMappingListSerializer(mappings, many=True)
                
                return Response({
                    'message': f'Doctors for patient {patient.full_name} retrieved successfully',
                    'patient': {
                        'id': patient.id,
                        'name': patient.full_name,
                        'email': patient.email
                    },
                    'count': mappings.count(),
                    'mappings': serializer.data
                }, status=status.HTTP_200_OK)
            
            except Patient.DoesNotExist:
                return Response({
                    'error': 'Patient not found'
                }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'DELETE':
        try:
            mapping = get_object_or_404(
                PatientDoctorMapping,
                id=id,
                patient__created_by=request.user,
                is_active=True
            )
            
            # Soft delete
            mapping.is_active = False
            mapping.status = 'CANCELLED'
            mapping.save()
            
            return Response({
                'message': 'Doctor removed from patient successfully'
            }, status=status.HTTP_200_OK)
        
        except PatientDoctorMapping.DoesNotExist:
            return Response({
                'error': 'Mapping not found'
            }, status=status.HTTP_404_NOT_FOUND)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

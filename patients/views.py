from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Patient
from .serializers import PatientSerializer, PatientCreateSerializer, PatientUpdateSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def patient_list_create(request):
    """
    GET /api/patients/ - Retrieve all patients created by the authenticated user
    POST /api/patients/ - Add a new patient
    """
    if request.method == 'GET':
        try:
            patients = Patient.objects.filter(created_by=request.user, is_active=True)
            serializer = PatientSerializer(patients, many=True)
            
            return Response({
                'message': 'Patients retrieved successfully',
                'count': patients.count(),
                'patients': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'POST':
        try:
            serializer = PatientCreateSerializer(data=request.data, context={'request': request})
            if serializer.is_valid():
                patient = serializer.save()
                return Response({
                    'message': 'Patient created successfully',
                    'patient': PatientSerializer(patient).data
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


@api_view(['GET', 'PUT', 'DELETE'])
@permission_classes([IsAuthenticated])
def patient_detail(request, patient_id):
    """
    GET /api/patients/<id>/ - Get details of a specific patient
    PUT /api/patients/<id>/ - Update patient details
    DELETE /api/patients/<id>/ - Delete a patient record
    """
    try:
        patient = get_object_or_404(
            Patient, 
            id=patient_id, 
            created_by=request.user, 
            is_active=True
        )
    except Patient.DoesNotExist:
        return Response({
            'error': 'Patient not found'
        }, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        try:
            serializer = PatientSerializer(patient)
            return Response({
                'message': 'Patient retrieved successfully',
                'patient': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'PUT':
        try:
            serializer = PatientUpdateSerializer(patient, data=request.data, partial=True)
            if serializer.is_valid():
                updated_patient = serializer.save()
                return Response({
                    'message': 'Patient updated successfully',
                    'patient': PatientSerializer(updated_patient).data
                }, status=status.HTTP_200_OK)
            
            return Response({
                'error': 'Validation failed',
                'details': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'DELETE':
        try:
            # Soft delete
            patient.is_active = False
            patient.save()
            
            return Response({
                'message': 'Patient deleted successfully'
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Doctor
from .serializers import DoctorSerializer, DoctorCreateSerializer, DoctorUpdateSerializer, DoctorListSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAuthenticated])
def doctor_list_create(request):
    """
    GET /api/doctors/ - Retrieve all doctors
    POST /api/doctors/ - Add a new doctor
    """
    if request.method == 'GET':
        try:
            doctors = Doctor.objects.filter(is_active=True)
            
            # Filter by specialization if provided
            specialization = request.GET.get('specialization')
            if specialization:
                doctors = doctors.filter(specialization=specialization)
            
            # Filter by city if provided
            city = request.GET.get('city')
            if city:
                doctors = doctors.filter(city__icontains=city)
            
            # Filter by verified status if provided
            is_verified = request.GET.get('is_verified')
            if is_verified is not None:
                is_verified_bool = is_verified.lower() == 'true'
                doctors = doctors.filter(is_verified=is_verified_bool)
            
            serializer = DoctorListSerializer(doctors, many=True)
            
            return Response({
                'message': 'Doctors retrieved successfully',
                'count': doctors.count(),
                'doctors': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'POST':
        try:
            serializer = DoctorCreateSerializer(data=request.data, context={'request': request})
            if serializer.is_valid():
                doctor = serializer.save()
                return Response({
                    'message': 'Doctor created successfully',
                    'doctor': DoctorSerializer(doctor).data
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
def doctor_detail(request, doctor_id):
    """
    GET /api/doctors/<id>/ - Get details of a specific doctor
    PUT /api/doctors/<id>/ - Update doctor details
    DELETE /api/doctors/<id>/ - Delete a doctor record
    """
    try:
        doctor = get_object_or_404(Doctor, id=doctor_id, is_active=True)
    except Doctor.DoesNotExist:
        return Response({
            'error': 'Doctor not found'
        }, status=status.HTTP_404_NOT_FOUND)
    
    if request.method == 'GET':
        try:
            serializer = DoctorSerializer(doctor)
            return Response({
                'message': 'Doctor retrieved successfully',
                'doctor': serializer.data
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
    elif request.method == 'PUT':
        try:
            serializer = DoctorUpdateSerializer(doctor, data=request.data, partial=True)
            if serializer.is_valid():
                updated_doctor = serializer.save()
                return Response({
                    'message': 'Doctor updated successfully',
                    'doctor': DoctorSerializer(updated_doctor).data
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
            doctor.is_active = False
            doctor.save()
            
            return Response({
                'message': 'Doctor deleted successfully'
            }, status=status.HTTP_200_OK)
        
        except Exception as e:
            return Response({
                'error': 'Internal server error',
                'details': str(e)
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
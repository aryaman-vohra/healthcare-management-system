from rest_framework import generics, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django_filters.rest_framework import DjangoFilterBackend
from django.db.models import Q
from .models import PatientDoctorMapping, Appointment
from .serializers import (
    PatientDoctorMappingSerializer, 
    PatientDoctorMappingListSerializer,
    AppointmentSerializer
)
from patients.models import Patient
from doctors.models import Doctor

class PatientDoctorMappingListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]  # Fixed
    filterset_fields = ['is_active']
    search_fields = ['patient__name', 'doctor__name', 'doctor__specialization']  # Fixed field names
    ordering_fields = ['assigned_at']
    ordering = ['-assigned_at']
    
    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(assigned_by=self.request.user)
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PatientDoctorMappingListSerializer
        return PatientDoctorMappingSerializer
    
    def perform_create(self, serializer):
        serializer.save(assigned_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            self.perform_create(serializer)
            return Response({
                'message': 'Doctor assigned to patient successfully',
                'mapping': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'message': 'Failed to assign doctor to patient',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

class PatientDoctorMappingDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = PatientDoctorMappingSerializer
    lookup_field = 'id'
    
    def get_queryset(self):
        return PatientDoctorMapping.objects.filter(assigned_by=self.request.user)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'message': 'Doctor unassigned from patient successfully'
        }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def get_patient_doctors(request, patient_id):
    try:
        patient = Patient.objects.get(id=patient_id, created_by=request.user)
        mappings = PatientDoctorMapping.objects.filter(
            patient=patient, 
            assigned_by=request.user, 
            is_active=True
        )
        serializer = PatientDoctorMappingListSerializer(mappings, many=True)
        return Response({
            'patient': patient.name,
            'assigned_doctors': serializer.data
        })
    except Patient.DoesNotExist:
        return Response({
            'error': 'Patient not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([permissions.IsAuthenticated])
def remove_doctor_from_patient(request, mapping_id):
    try:
        mapping = PatientDoctorMapping.objects.get(
            id=mapping_id, 
            assigned_by=request.user,
            is_active=True
        )
        mapping.is_active = False
        mapping.save()
        return Response({
            'message': f'Dr. {mapping.doctor.name} unassigned from {mapping.patient.name}'
        })
    except PatientDoctorMapping.DoesNotExist:
        return Response({
            'error': 'Mapping not found'
        }, status=status.HTTP_404_NOT_FOUND)

class AppointmentListCreateView(generics.ListCreateAPIView):
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]  # Fixed
    filterset_fields = ['status', 'mapping__patient', 'mapping__doctor']
    search_fields = ['mapping__patient__name', 'mapping__doctor__name']  # Fixed field names
    ordering = ['appointment_date']
    
    def get_queryset(self):
        return Appointment.objects.filter(created_by=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


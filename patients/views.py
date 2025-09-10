from rest_framework import generics, permissions, status, filters
from rest_framework.response import Response
from rest_framework.decorators import api_view, permission_classes
from django_filters.rest_framework import DjangoFilterBackend
from .models import Patient
from .serializers import PatientSerializer, PatientListSerializer

class PatientListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['gender', 'blood_group', 'is_active']
    search_fields = ['name', 'email', 'phone_number']
    ordering_fields = ['created_at', 'name', 'date_of_birth']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user, is_active=True)
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return PatientListSerializer
        return PatientSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            self.perform_create(serializer)
            return Response({
                'message': 'Patient created successfully',
                'patient': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'message': 'Failed to create patient',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

class PatientRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = PatientSerializer
    lookup_field = 'id'
    
    def get_queryset(self):
        return Patient.objects.filter(created_by=self.request.user)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response({
                'message': 'Patient updated successfully',
                'patient': serializer.data
            })
        return Response({
            'message': 'Failed to update patient',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'message': 'Patient deleted successfully'
        }, status=status.HTTP_200_OK)
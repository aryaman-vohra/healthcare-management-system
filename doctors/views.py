from rest_framework import generics, permissions, status, filters
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer

class DoctorListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]  # Fixed
    filterset_fields = ['specialization', 'gender', 'is_active']
    search_fields = ['name', 'email', 'phone_number', 'specialization']
    ordering_fields = ['created_at', 'name', 'years_of_experience', 'consultation_fee']
    ordering = ['-created_at']
    
    def get_queryset(self):
        return Doctor.objects.filter(created_by=self.request.user, is_active=True)
    
    def get_serializer_class(self):
        if self.request.method == 'GET':
            return DoctorListSerializer
        return DoctorSerializer
    
    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)
    
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            self.perform_create(serializer)
            return Response({
                'message': 'Doctor created successfully',
                'doctor': serializer.data
            }, status=status.HTTP_201_CREATED)
        return Response({
            'message': 'Failed to create doctor',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)

class DoctorRetrieveUpdateDestroyView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = DoctorSerializer
    lookup_field = 'id'
    
    def get_queryset(self):
        return Doctor.objects.filter(created_by=self.request.user)
    
    def update(self, request, *args, **kwargs):
        partial = kwargs.pop('partial', False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            self.perform_update(serializer)
            return Response({
                'message': 'Doctor updated successfully',
                'doctor': serializer.data
            })
        return Response({
            'message': 'Failed to update doctor',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_active = False
        instance.save()
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_200_OK)
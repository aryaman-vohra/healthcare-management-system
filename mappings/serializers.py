from rest_framework import serializers
from .models import PatientDoctorMapping, Appointment
from patients.serializers import PatientListSerializer
from doctors.serializers import DoctorListSerializer
from datetime import datetime
from django.utils import timezone

class PatientDoctorMappingSerializer(serializers.ModelSerializer):
    patient_details = PatientListSerializer(source='patient', read_only=True)
    doctor_details = DoctorListSerializer(source='doctor', read_only=True)
    assigned_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient', 'doctor', 'patient_details', 'doctor_details',
            'assigned_by', 'assigned_at', 'notes', 'is_active'
        ]
        read_only_fields = ['id', 'assigned_by', 'assigned_at']
    
    def validate(self, data):
        user = self.context['request'].user
        patient = data.get('patient')
        doctor = data.get('doctor')
        
        # Check if patient belongs to the authenticated user
        if patient.created_by != user:
            raise serializers.ValidationError("You can only assign your own patients")
        
        # Check if doctor belongs to the authenticated user
        if doctor.created_by != user:
            raise serializers.ValidationError("You can only assign your own doctors")
        
        # Check if mapping already exists
        if self.instance is None:  # Creating new mapping
            if PatientDoctorMapping.objects.filter(
                patient=patient, 
                doctor=doctor, 
                assigned_by=user,
                is_active=True
            ).exists():
                raise serializers.ValidationError("This patient is already assigned to this doctor")
        
        return data

class PatientDoctorMappingListSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='patient.name', read_only=True)
    doctor_name = serializers.CharField(source='doctor.name', read_only=True)
    doctor_specialization = serializers.CharField(source='doctor.get_specialization_display', read_only=True)
    
    class Meta:
        model = PatientDoctorMapping
        fields = [
            'id', 'patient_name', 'doctor_name', 'doctor_specialization',
            'assigned_at', 'is_active'
        ]

class AppointmentSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source='mapping.patient.name', read_only=True)
    doctor_name = serializers.CharField(source='mapping.doctor.name', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = Appointment
        fields = [
            'id', 'mapping', 'patient_name', 'doctor_name', 
            'appointment_date', 'duration', 'status', 'status_display',
            'notes', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def validate_appointment_date(self, value):
        # Make the input timezone-aware if it's naive
        if timezone.is_naive(value):
            value = timezone.make_aware(value)
        
        if value < timezone.now():
            raise serializers.ValidationError("Appointment date cannot be in the past")
        return value
    
    def validate_mapping(self, value):
        user = self.context['request'].user
        if value.assigned_by != user:
            raise serializers.ValidationError("You can only create appointments for your own patient-doctor mappings")
        return value

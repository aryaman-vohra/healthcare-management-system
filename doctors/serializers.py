from rest_framework import serializers
from .models import Doctor
from datetime import date, time

class DoctorSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    created_by = serializers.StringRelatedField(read_only=True)
    specialization_display = serializers.CharField(source='get_specialization_display', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone_number', 'specialization', 
            'specialization_display', 'license_number', 'years_of_experience', 
            'gender', 'date_of_birth', 'address', 'qualification', 
            'consultation_fee', 'available_from', 'available_to', 
            'created_by', 'created_at', 'updated_at', 'is_active', 'age'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at', 'age']
    
    def validate_date_of_birth(self, value):
        if value > date.today():
            raise serializers.ValidationError("Date of birth cannot be in the future")
        return value
    
    def validate_years_of_experience(self, value):
        if value < 0 or value > 60:
            raise serializers.ValidationError("Years of experience must be between 0 and 60")
        return value
    
    def validate_consultation_fee(self, value):
        if value < 0:
            raise serializers.ValidationError("Consultation fee cannot be negative")
        return value
    
    def validate(self, data):
        available_from = data.get('available_from')
        available_to = data.get('available_to')
        
        if available_from and available_to and available_from >= available_to:
            raise serializers.ValidationError("Available from time must be before available to time")
        
        return data
    
    def validate_email(self, value):
        user = self.context['request'].user
        if self.instance:  # Update case
            if Doctor.objects.filter(email=value, created_by=user).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("Doctor with this email already exists")
        else:  # Create case
            if Doctor.objects.filter(email=value, created_by=user).exists():
                raise serializers.ValidationError("Doctor with this email already exists")
        return value

class DoctorListSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    specialization_display = serializers.CharField(source='get_specialization_display', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'email', 'phone_number', 'specialization', 
            'specialization_display', 'years_of_experience', 'age', 
            'consultation_fee', 'created_at', 'is_active'
        ]
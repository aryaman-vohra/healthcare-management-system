from rest_framework import serializers
from .models import Patient
from datetime import date

class PatientSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Patient
        fields = [
            'id', 'name', 'email', 'phone_number', 'date_of_birth', 
            'gender', 'address', 'blood_group', 'emergency_contact', 
            'medical_history', 'created_by', 'created_at', 'updated_at', 
            'is_active', 'age'
        ]
        read_only_fields = ['id', 'created_by', 'created_at', 'updated_at', 'age']
    
    def validate_date_of_birth(self, value):
        if value > date.today():
            raise serializers.ValidationError("Date of birth cannot be in the future")
        if value.year < 1900:
            raise serializers.ValidationError("Invalid date of birth")
        return value
    
    def validate_email(self, value):
        user = self.context['request'].user
        if self.instance:  # Update case
            if Patient.objects.filter(email=value, created_by=user).exclude(id=self.instance.id).exists():
                raise serializers.ValidationError("Patient with this email already exists")
        else:  # Create case
            if Patient.objects.filter(email=value, created_by=user).exists():
                raise serializers.ValidationError("Patient with this email already exists")
        return value

class PatientListSerializer(serializers.ModelSerializer):
    age = serializers.ReadOnlyField()
    
    class Meta:
        model = Patient
        fields = ['id', 'name', 'email', 'phone_number', 'age', 'gender', 'created_at', 'is_active']

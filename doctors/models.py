from django.db import models
from django.contrib.auth.models import User
from django.core.validators import EmailValidator, RegexValidator
import uuid

class Doctor(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    ]
    
    SPECIALIZATION_CHOICES = [
        ('CARDIO', 'Cardiology'),
        ('NEURO', 'Neurology'),
        ('ORTHO', 'Orthopedics'),
        ('PEDIA', 'Pediatrics'),
        ('GYNE', 'Gynecology'),
        ('DERM', 'Dermatology'),
        ('PSYCH', 'Psychiatry'),
        ('GENERAL', 'General Medicine'),
        ('SURGERY', 'Surgery'),
        ('ENT', 'ENT'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    email = models.EmailField(validators=[EmailValidator()])
    phone_number = models.CharField(
        max_length=15,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$', 'Invalid phone number')]
    )
    specialization = models.CharField(max_length=20, choices=SPECIALIZATION_CHOICES)
    license_number = models.CharField(max_length=50, unique=True)
    years_of_experience = models.PositiveIntegerField()
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    date_of_birth = models.DateField()
    address = models.TextField()
    qualification = models.CharField(max_length=200)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    available_from = models.TimeField()
    available_to = models.TimeField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='doctors_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-created_at']
        unique_together = ['email', 'created_by']
    
    def __str__(self):
        return f"Dr. {self.name} - {self.get_specialization_display()}"
    
    @property
    def age(self):
        from datetime import date
        today = date.today()
        return today.year - self.date_of_birth.year - ((today.month, today.day) < (self.date_of_birth.month, self.date_of_birth.day))

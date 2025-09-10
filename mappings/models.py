from django.db import models
from django.contrib.auth.models import User
from patients.models import Patient
from doctors.models import Doctor
from django.core.validators import MinValueValidator, MaxValueValidator
from django.core.exceptions import ValidationError
from django.utils import timezone
import uuid


class PatientDoctorMapping(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='doctor_mappings')
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='patient_mappings')
    assigned_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mappings_created')
    assigned_at = models.DateTimeField(auto_now_add=True)
    notes = models.TextField(blank=True, help_text="Additional notes about this patient-doctor assignment")
    is_active = models.BooleanField(default=True)
    priority = models.CharField(
        max_length=10,
        choices=[
            ('LOW', 'Low'),
            ('MEDIUM', 'Medium'),
            ('HIGH', 'High'),
            ('URGENT', 'Urgent'),
        ],
        default='MEDIUM',
        help_text="Priority level of this patient-doctor assignment"
    )
    
    class Meta:
        unique_together = ['patient', 'doctor', 'assigned_by']
        ordering = ['-assigned_at']
        verbose_name = "Patient Doctor Mapping"
        verbose_name_plural = "Patient Doctor Mappings"
        indexes = [
            models.Index(fields=['patient', 'is_active']),
            models.Index(fields=['doctor', 'is_active']),
            models.Index(fields=['assigned_by', 'is_active']),
        ]
    
    def __str__(self):
        return f"{self.patient.name} -> Dr. {self.doctor.name}"
    
    def clean(self):
        """Custom validation for the model"""
        if self.patient and self.doctor:
            # Check if patient and doctor belong to the same user
            if self.patient.created_by != self.assigned_by:
                raise ValidationError("Patient must belong to the assigning user")
            if self.doctor.created_by != self.assigned_by:
                raise ValidationError("Doctor must belong to the assigning user")
    
    def save(self, *args, **kwargs):
        self.clean()
        super().save(*args, **kwargs)
    
    @property
    def days_assigned(self):
        """Calculate how many days since assignment"""
        return (timezone.now() - self.assigned_at).days
    
    @property
    def total_appointments(self):
        """Count total appointments for this mapping"""
        return self.appointments.count()
    
    @property
    def completed_appointments(self):
        """Count completed appointments for this mapping"""
        return self.appointments.filter(status='COMPLETED').count()


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('CONFIRMED', 'Confirmed'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
        ('NO_SHOW', 'No Show'),
        ('RESCHEDULED', 'Rescheduled'),
    ]
    
    APPOINTMENT_TYPE_CHOICES = [
        ('CONSULTATION', 'Consultation'),
        ('FOLLOW_UP', 'Follow-up'),
        ('EMERGENCY', 'Emergency'),
        ('ROUTINE_CHECKUP', 'Routine Checkup'),
        ('PROCEDURE', 'Procedure'),
        ('VACCINATION', 'Vaccination'),
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    mapping = models.ForeignKey(
        PatientDoctorMapping, 
        on_delete=models.CASCADE, 
        related_name='appointments'
    )
    appointment_date = models.DateTimeField(help_text="Date and time of the appointment")
    duration = models.PositiveIntegerField(
        default=30,
        validators=[MinValueValidator(15), MaxValueValidator(480)],
        help_text="Duration in minutes (15-480 minutes)"
    )
    status = models.CharField(
        max_length=15, 
        choices=STATUS_CHOICES, 
        default='SCHEDULED'
    )
    appointment_type = models.CharField(
        max_length=20,
        choices=APPOINTMENT_TYPE_CHOICES,
        default='CONSULTATION'
    )
    notes = models.TextField(blank=True, help_text="Notes about the appointment")
    symptoms = models.TextField(blank=True, help_text="Patient reported symptoms")
    diagnosis = models.TextField(blank=True, help_text="Doctor's diagnosis")
    prescription = models.TextField(blank=True, help_text="Prescribed medications")
    follow_up_required = models.BooleanField(default=False)
    follow_up_date = models.DateTimeField(null=True, blank=True)
    consultation_fee = models.DecimalField(
        max_digits=10, 
        decimal_places=2, 
        null=True, 
        blank=True,
        help_text="Fee for this specific appointment"
    )
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='appointments_created')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    cancelled_by = models.ForeignKey(
        User, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='appointments_cancelled'
    )
    cancellation_reason = models.TextField(blank=True)
    
    class Meta:
        ordering = ['appointment_date']
        verbose_name = "Appointment"
        verbose_name_plural = "Appointments"
        indexes = [
            models.Index(fields=['appointment_date', 'status']),
            models.Index(fields=['mapping', 'status']),
            models.Index(fields=['created_by', 'appointment_date']),
        ]
    
    def __str__(self):
        return f"Appointment: {self.mapping.patient.name} with Dr. {self.mapping.doctor.name} on {self.appointment_date.strftime('%Y-%m-%d %H:%M')}"
    
    def clean(self):
        """Custom validation for appointments"""
        if self.appointment_date:
            # Check if appointment is not in the past (except for updates)
            if not self.pk and self.appointment_date < timezone.now():
                raise ValidationError("Appointment date cannot be in the past")
            
            # Check if follow-up date is after appointment date
            if self.follow_up_date and self.follow_up_date <= self.appointment_date:
                raise ValidationError("Follow-up date must be after appointment date")
        
        # Validate mapping belongs to created_by user
        if self.mapping and self.created_by:
            if self.mapping.assigned_by != self.created_by:
                raise ValidationError("You can only create appointments for your own patient-doctor mappings")
    
    def save(self, *args, **kwargs):
        self.clean()
        
        # Set cancellation timestamp when status changes to cancelled
        if self.status == 'CANCELLED' and not self.cancelled_at:
            self.cancelled_at = timezone.now()
        
        # Set consultation fee from doctor's default if not provided
        if not self.consultation_fee and self.mapping.doctor.consultation_fee:
            self.consultation_fee = self.mapping.doctor.consultation_fee
        
        super().save(*args, **kwargs)
    
    @property
    def patient_name(self):
        """Get patient name from mapping"""
        return self.mapping.patient.name
    
    @property
    def doctor_name(self):
        """Get doctor name from mapping"""
        return self.mapping.doctor.name
    
    @property
    def doctor_specialization(self):
        """Get doctor specialization from mapping"""
        return self.mapping.doctor.get_specialization_display()
    
    @property
    def is_past_due(self):
        """Check if appointment is past due"""
        return self.appointment_date < timezone.now() and self.status in ['SCHEDULED', 'CONFIRMED']
    
    @property
    def duration_hours(self):
        """Get duration in hours"""
        return self.duration / 60
    
    def cancel_appointment(self, user, reason=""):
        """Cancel the appointment"""
        self.status = 'CANCELLED'
        self.cancelled_at = timezone.now()
        self.cancelled_by = user
        self.cancellation_reason = reason
        self.save()
    
    def reschedule_appointment(self, new_date, user):
        """Reschedule the appointment"""
        if new_date <= timezone.now():
            raise ValidationError("New appointment date must be in the future")
        
        self.appointment_date = new_date
        self.status = 'RESCHEDULED'
        self.save()
        
        # You might want to create a new appointment record instead
        # depending on your business logic
    
    def complete_appointment(self, diagnosis="", prescription="", notes=""):
        """Mark appointment as completed"""
        self.status = 'COMPLETED'
        if diagnosis:
            self.diagnosis = diagnosis
        if prescription:
            self.prescription = prescription
        if notes:
            self.notes = notes
        self.save()


class AppointmentHistory(models.Model):
    """Track changes to appointments for audit purposes"""
    appointment = models.ForeignKey(
        Appointment, 
        on_delete=models.CASCADE, 
        related_name='history'
    )
    action = models.CharField(max_length=20)  # CREATED, UPDATED, CANCELLED, etc.
    changed_by = models.ForeignKey(User, on_delete=models.CASCADE)
    changed_at = models.DateTimeField(auto_now_add=True)
    old_values = models.JSONField(blank=True, null=True)
    new_values = models.JSONField(blank=True, null=True)
    notes = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-changed_at']
        verbose_name = "Appointment History"
        verbose_name_plural = "Appointment Histories"
    
    def __str__(self):
        return f"{self.appointment} - {self.action} by {self.changed_by.username}"


class MedicalRecord(models.Model):
    """Additional medical records for appointments"""
    appointment = models.OneToOneField(
        Appointment,
        on_delete=models.CASCADE,
        related_name='medical_record'
    )
    vital_signs = models.JSONField(
        blank=True,
        null=True,
        help_text="Store vital signs like BP, temperature, etc."
    )
    lab_results = models.TextField(blank=True)
    imaging_results = models.TextField(blank=True)
    treatment_plan = models.TextField(blank=True)
    next_visit_instructions = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Medical Record"
        verbose_name_plural = "Medical Records"
    
    def __str__(self):
        return f"Medical Record for {self.appointment}"
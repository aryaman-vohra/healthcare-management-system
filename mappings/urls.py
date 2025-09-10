from django.urls import path
from . import views

urlpatterns = [
    path('', views.PatientDoctorMappingListCreateView.as_view(), name='mapping-list-create'),
    path('<uuid:id>/', views.PatientDoctorMappingDetailView.as_view(), name='mapping-detail'),
    path('<uuid:patient_id>/doctors/', views.get_patient_doctors, name='patient-doctors'),
    path('remove/<uuid:mapping_id>/', views.remove_doctor_from_patient, name='remove-mapping'),
    path('appointments/', views.AppointmentListCreateView.as_view(), name='appointment-list-create'),
]

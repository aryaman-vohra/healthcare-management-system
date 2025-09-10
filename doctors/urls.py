from django.urls import path
from . import views

urlpatterns = [
    path('', views.DoctorListCreateView.as_view(), name='doctor-list-create'),
    path('<uuid:id>/', views.DoctorRetrieveUpdateDestroyView.as_view(), name='doctor-detail'),
]
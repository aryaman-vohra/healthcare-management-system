# 🏥 Healthcare Management System

A comprehensive Django REST API for managing healthcare operations including patient management, doctor profiles, appointment scheduling, and administrative features.

## 📋 Table of Contents

- [Features](#features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Database Setup](#database-setup)
- [Running the Application](#running-the-application)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Project Structure](#project-structure)


## ✨ Features

### 🔐 Authentication & Authorization
- JWT-based authentication
- User registration and login
- Secure API endpoints
- Token refresh functionality

### 👥 Patient Management
- Complete patient profiles with medical history
- Contact information and emergency contacts
- Age calculation and demographic data
- Full CRUD operations (Create, Read, Update, Delete)

### 👨‍⚕️ Doctor Management
- Detailed doctor profiles with specializations
- License and qualification tracking
- Consultation fees and availability scheduling
- Experience tracking and certifications

### 📅 Appointment Scheduling
- Link patients with doctors
- Appointment status tracking (Scheduled, Confirmed, Completed, etc.)
- Time and date validation
- Appointment notes and follow-up tracking

### 🔗 Patient-Doctor Relationships
- Create mappings between patients and healthcare providers
- Priority levels for assignments
- Assignment history and notes

### 🎛️ Administration
- Django admin interface for data management
- User permissions and roles
- Data visualization and reporting

## 🛠️ Technology Stack

- **Backend Framework:** Django 4.2.7
- **API Framework:** Django REST Framework 3.14.0
- **Authentication:** JWT (JSON Web Tokens) with djangorestframework-simplejwt
- **Database:** PostgreSQL
- **Environment Management:** python-decouple
- **CORS Handling:** django-cors-headers
- **Filtering:** django-filter

## 📋 Prerequisites

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip (Python package manager)
- Git

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <your-repository-url>
cd healthcare_project
```

### 2. Create Virtual Environment
```bash
python -m venv healthcare_env
healthcare_env\Scripts\activate  # On Windows
# or
source healthcare_env/bin/activate  # On Linux/Mac
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```sql
-- Create PostgreSQL database
CREATE DATABASE healthcare_db;
CREATE USER postgres WITH PASSWORD 'your_password_here';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO postgres;
```

### 5. Environment Configuration
Create a `.env` file in the project root:

```env
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=healthcare_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432
```

## ⚙️ Configuration

### Django Settings
The main settings are configured in `healthcare_project/settings.py`:

- **Database:** PostgreSQL with connection pooling
- **Authentication:** JWT with 1-hour access tokens
- **CORS:** Configured for frontend integration
- **Static Files:** Properly configured for production
- **Security:** CSRF protection and secure headers

### URL Configuration
Main URL patterns in `healthcare_project/urls.py`:
- `/` - API homepage with endpoint documentation
- `/admin/` - Django admin interface
- `/api/auth/` - Authentication endpoints
- `/api/patients/` - Patient management
- `/api/doctors/` - Doctor management
- `/api/mappings/` - Patient-doctor relationships and appointments

## 🗄️ Database Setup

### 1. Install PostgreSQL
Download and install PostgreSQL from the official website.

### 2. Create Database and User
```sql
-- Connect to PostgreSQL as superuser
psql -U postgres

-- Create database and user
CREATE DATABASE healthcare_db;
CREATE USER healthcare_user WITH PASSWORD 'secure_password';
GRANT ALL PRIVILEGES ON DATABASE healthcare_db TO healthcare_user;
```

### 3. Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create Superuser
```bash
python manage.py createsuperuser
```

## ▶️ Running the Application

### Development Server
```bash
# Activate virtual environment
healthcare_env\Scripts\activate

# Start development server
python manage.py runserver

# Server will be available at: http://127.0.0.1:8000/
```

### Production Deployment
```bash
# Collect static files
python manage.py collectstatic

# Use a production WSGI server (Gunicorn, uWSGI, etc.)
# Configure your web server (Nginx, Apache) for static files
```

## 📚 API Documentation

### Base URL
```
http://127.0.0.1:8000/api/
```

### Authentication Endpoints

#### Register User
```http
POST /api/auth/register/
Content-Type: application/json

{
  "username": "doctor_smith",
  "email": "doctor@example.com",
  "password": "securepass123",
  "password_confirm": "securepass123"
}
```

#### Login
```http
POST /api/auth/login/
Content-Type: application/json

{
  "username": "doctor_smith",
  "password": "securepass123"
}
```

#### Get Profile
```http
GET /api/auth/profile/
Authorization: Bearer <your-jwt-token>
```

### Patient Management

#### List Patients
```http
GET /api/patients/
Authorization: Bearer <your-jwt-token>
```

#### Create Patient
```http
POST /api/patients/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone_number": "+1234567890",
  "date_of_birth": "1990-01-01",
  "gender": "M",
  "address": "123 Main Street",
  "blood_group": "O+",
  "medical_history": "No significant history"
}
```

#### Update Patient
```http
PATCH /api/patients/{uuid}/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "medical_history": "Updated medical history"
}
```

### Doctor Management

#### List Doctors
```http
GET /api/doctors/
Authorization: Bearer <your-jwt-token>
```

#### Create Doctor
```http
POST /api/doctors/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "name": "Dr. Sarah Johnson",
  "email": "sarah.johnson@example.com",
  "phone_number": "+1234567891",
  "specialization": "CARDIO",
  "license_number": "MD123456",
  "years_of_experience": 10,
  "gender": "F",
  "date_of_birth": "1985-03-15",
  "address": "456 Medical Center",
  "qualification": "MD, Cardiology",
  "consultation_fee": 150.00,
  "available_from": "09:00:00",
  "available_to": "17:00:00"
}
```

### Appointments & Mappings

#### Create Patient-Doctor Mapping
```http
POST /api/mappings/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "patient": "patient-uuid",
  "doctor": "doctor-uuid",
  "notes": "Primary care physician",
  "priority": "HIGH"
}
```

#### Create Appointment
```http
POST /api/mappings/appointments/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "mapping": "mapping-uuid",
  "appointment_date": "2026-01-15T10:00:00Z",
  "duration": 30,
  "status": "SCHEDULED",
  "appointment_type": "CONSULTATION",
  "notes": "Regular checkup"
}
```

### Manual API Testing
```bash
# Test homepage
curl http://127.0.0.1:8000/

# Test authentication
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'
```

### Postman Collection
Import the provided Postman collection for comprehensive API testing.

## 📁 Project Structure

```
healthcare_project/
├── healthcare_project/          # Main Django project
│   ├── __init__.py
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI configuration
│   └── asgi.py                 # ASGI configuration
├── authentication/              # User authentication app
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── migrations/
├── patients/                    # Patient management app
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── migrations/
├── doctors/                     # Doctor management app
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── migrations/
├── mappings/                    # Patient-doctor relationships
│   ├── models.py
│   ├── views.py
│   ├── serializers.py
│   ├── urls.py
│   └── migrations/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── .env.example                 # Environment variables template
└── README.md                    # This file
```

## 🔒 Security Features

- **JWT Authentication** with secure token handling
- **Password validation** with strength requirements
- **CSRF protection** on all forms
- **SQL injection prevention** with Django ORM
- **Cross-site scripting (XSS) protection**
- **Secure headers** and CORS configuration
- **User ownership validation** for data access

## 📈 Performance Features

- **Database indexing** on frequently queried fields
- **Query optimization** with select_related and prefetch_related
- **Pagination** for large datasets
- **Caching** ready for implementation
- **Background task** support (Celery ready)

## 🔧 Customization

### Adding New Specializations
Edit `doctors/models.py`:
```python
SPECIALIZATION_CHOICES = [
    ('CARDIO', 'Cardiology'),
    ('NEURO', 'Neurology'),
    ('DERM', 'Dermatology'),
    ('NEW_SPECIALTY', 'New Specialty Name'),
]
```

### Adding New Appointment Types
Edit `mappings/models.py`:
```python
APPOINTMENT_TYPE_CHOICES = [
    ('CONSULTATION', 'Consultation'),
    ('FOLLOW_UP', 'Follow-up'),
    ('NEW_TYPE', 'New Appointment Type'),
]
```

*This healthcare management system provides a solid foundation for medical practice
- ✅ **Doctor Management** (Full CRUD)
- ✅ **Appointment Scheduling** (Working)
- ✅ **Patient-Doctor Relationships** (Functional)
- ✅ **PostgreSQL Database** (Production-ready)
- ✅ **RESTful API** (Complete endpoints)
- ✅ **Admin Interface** (Django admin)
- ✅ **Security Features** (Authentication, validation)
- ✅ **Error Handling** (Comprehensive)
- ✅ **Data Validation** (All models validated)

## 🎯 **What I've Added:**

### ✅ **Complete CRUD Coverage

## 🔄 Complete CRUD Operations

### Patient Management CRUD

#### Create Patient
```http
POST /api/patients/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john.doe@example.com",
  "phone_number": "+1234567890",
  "date_of_birth": "1990-01-01",
  "gender": "M",
  "address": "123 Main Street",
  "blood_group": "O+",
  "medical_history": "No significant history"
}
```

#### Read Patients
```http
# List all patients
GET /api/patients/
Authorization: Bearer <your-jwt-token>

# Get specific patient by UUID
GET /api/patients/e5e7ca05-1e8e-467b-ac7d-aae4aaa018f2/
Authorization: Bearer <your-jwt-token>
```

#### Update Patient
```http
# Full update (PUT)
PUT /api/patients/e5e7ca05-1e8e-467b-ac7d-aae4aaa018f2/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "name": "John Doe Updated",
  "email": "john.doe.updated@example.com",
  "phone_number": "+1234567890",
  "date_of_birth": "1990-01-01",
  "gender": "M",
  "address": "123 Updated Street",
  "blood_group": "O+",
  "medical_history": "Updated medical history"
}

# Partial update (PATCH)
PATCH /api/patients/e5e7ca05-1e8e-467b-ac7d-aae4aaa018f2/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "phone_number": "+1987654321",
  "medical_history": "Updated with new information"
}
```

#### Delete Patient
```http
DELETE /api/patients/e5e7ca05-1e8e-467b-ac7d-aae4aaa018f2/
Authorization: Bearer <your-jwt-token>
```

### Doctor Management CRUD

#### Create Doctor
```http
POST /api/doctors/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "name": "Dr. Sarah Johnson",
  "email": "sarah.johnson@example.com",
  "phone_number": "+1234567891",
  "specialization": "CARDIO",
  "license_number": "MD123456",
  "years_of_experience": 10,
  "gender": "F",
  "date_of_birth": "1985-03-15",
  "address": "456 Medical Center",
  "qualification": "MD, Cardiology",
  "consultation_fee": 150.00,
  "available_from": "09:00:00",
  "available_to": "17:00:00"
}
```

#### Read Doctors
```http
# List all doctors
GET /api/doctors/
Authorization: Bearer <your-jwt-token>

# Get specific doctor by UUID
GET /api/doctors/f2432d69-e414-49be-9854-152d94f6bacb/
Authorization: Bearer <your-jwt-token>
```

#### Update Doctor
```http
PUT /api/doctors/f2432d69-e414-49be-9854-152d94f6bacb/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "name": "Dr. Sarah Johnson",
  "consultation_fee": 175.00,
  "available_to": "18:00:00"
}
```

#### Delete Doctor
```http
DELETE /api/doctors/f2432d69-e414-49be-9854-152d94f6bacb/
Authorization: Bearer <your-jwt-token>
```

### Patient-Doctor Mappings CRUD

#### Create Mapping
```http
POST /api/mappings/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "patient": "e5e7ca05-1e8e-467b-ac7d-aae4aaa018f2",
  "doctor": "f2432d69-e414-49be-9854-152d94f6bacb",
  "notes": "Primary care physician",
  "priority": "HIGH"
}
```

#### Read Mappings
```http
# List all mappings
GET /api/mappings/
Authorization: Bearer <your-jwt-token>

# Get specific mapping by UUID
GET /api/mappings/a199c56f-560d-4bf9-9d0e-119713fcb693/
Authorization: Bearer <your-jwt-token>
```

#### Update Mapping
```http
PATCH /api/mappings/a199c56f-560d-4bf9-9d0e-119713fcb693/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "notes": "Updated care notes",
  "priority": "MEDIUM"
}
```

#### Delete Mapping
```http
DELETE /api/mappings/a199c56f-560d-4bf9-9d0e-119713fcb693/
Authorization: Bearer <your-jwt-token>
```

### Appointments CRUD

#### Create Appointment
```http
POST /api/mappings/appointments/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "mapping": "a199c56f-560d-4bf9-9d0e-119713fcb693",
  "appointment_date": "2026-01-15T10:00:00Z",
  "duration": 30,
  "status": "SCHEDULED",
  "appointment_type": "CONSULTATION",
  "notes": "Initial consultation"
}
```

#### Read Appointments
```http
# List all appointments
GET /api/mappings/appointments/
Authorization: Bearer <your-jwt-token>

# Get specific appointment by UUID
GET /api/mappings/appointments/38c2b06f-b6a7-4554-8c1f-f1c5dd323efb/
Authorization: Bearer <your-jwt-token>
```

#### Update Appointment
```http
PATCH /api/mappings/appointments/38c2b06f-b6a7-4554-8c1f-f1c5dd323efb/
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "status": "CONFIRMED",
  "notes": "Patient confirmed appointment"
}
```

#### Delete Appointment
```http
DELETE /api/mappings/appointments/38c2b06f-b6a7-4554-8c1f-f1c5dd323efb/
Authorization: Bearer <your-jwt-token>
```

### Error Handling Examples

#### 401 Unauthorized
```http
GET /api/patients/
# Response: {"detail": "Authentication credentials were not provided."}
```

#### 404 Not Found
```http
GET /api/patients/invalid-uuid/
# Response: {"detail": "Not found."}
```

#### 400 Bad Request
```http
POST /api/patients/
Content-Type: application/json

{
  "email": "existing@example.com"  # Duplicate email
}
# Response: {"email": ["Patient with this email already exists."]}
```

#### 403 Forbidden
```http
POST /api/mappings/
Content-Type: application/json

{
  "patient": "other-users-patient-uuid",
  "doctor": "your-doctor-uuid"
}
# Response: {"detail": "You can only assign your own patients."}
```

Thankyou
Made by Aryaman_Vohra


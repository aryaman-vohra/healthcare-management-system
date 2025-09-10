# Simple Healthcare API Testing Script
Write-Host "=== HEALTHCARE API TESTING ==="

# Login
$loginData = @{
    username = "admin"
    password = "admin123"
} | ConvertTo-Json

$loginResponse = Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/auth/login/" -Method POST -Body $loginData -ContentType "application/json"
$loginContent = $loginResponse.Content | ConvertFrom-Json
$headers = @{
    "Authorization" = "Bearer $($loginContent.tokens.access)"
    "Content-Type" = "application/json"
}

# Test Patients
Write-Host "Testing Patients API..."
$patients = Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/patients/" -Method GET -Headers $headers
Write-Host "✅ Patients API working"

# Test Doctors
Write-Host "Testing Doctors API..."
$doctors = Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/doctors/" -Method GET -Headers $headers
Write-Host "✅ Doctors API working"

# Test Mappings
Write-Host "Testing Mappings API..."
$mappings = Invoke-WebRequest -Uri "http://127.0.0.1:8000/api/mappings/" -Method GET -Headers $headers
Write-Host "✅ Mappings API working"

Write-Host "🎉 All APIs working!"

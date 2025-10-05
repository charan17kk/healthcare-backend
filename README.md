# 🏥 Healthcare Backend API

A simple Django REST API for managing patients, doctors, and their appointments.

## 📝 Prerequisites

- Python 3.8 or higher installed
- pip (Python package manager)
- Git
- PostgreSQL database installed and running

## 🚀 Quick Setup (5 minutes)

### Step 1: Download the Code

```bash
git clone <your-repo-url>
cd python-code
```

### Step 2: Install Python Requirements

```bash
# Create virtual environment
python -m venv healthcare_env

# Activate it (Windows)
healthcare_env\Scripts\activate

# Install packages
pip install -r requirements.txt
```

### Step 3: Setup Database

```bash
# Install PostgreSQL first, then run:
python setup_postgres.py
python main.py migrate
```

### Step 4: Start the Server

```bash
python main.py runserver
```

✅ **Your API is now running at:** `http://127.0.0.1:8000`

---

## 🧪 Test All APIs (Copy & Paste)

### 1️⃣ **Register a User**

```bash
curl -X POST http://127.0.0.1:8000/api/auth/register/ \
-H "Content-Type: application/json" \
-d '{
  "username": "testuser",
  "email": "test@example.com",
  "password": "testpass123",
  "first_name": "Test",
  "last_name": "User"
}'
```

### 2️⃣ **Login & Get Token**

```bash
curl -X POST http://127.0.0.1:8000/api/auth/login/ \
-H "Content-Type: application/json" \
-d '{
  "username": "testuser",
  "password": "testpass123"
}'
```

**📝 Copy the `access` token from response for next steps!**

### 3️⃣ **Add a Patient**

```bash
curl -X POST http://127.0.0.1:8000/api/patients/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE" \
-H "Content-Type: application/json" \
-d '{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "phone": "1234567890",
  "date_of_birth": "1990-01-01",
  "gender": "MALE",
  "address": "123 Main St",
  "medical_history": "No major issues"
}'
```

### 4️⃣ **Add a Doctor**

```bash
curl -X POST http://127.0.0.1:8000/api/doctors/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE" \
-H "Content-Type: application/json" \
-d '{
  "first_name": "Dr. Jane",
  "last_name": "Smith",
  "email": "drjane@example.com",
  "phone": "9876543210",
  "specialization": "CARDIOLOGY",
  "license_number": "MD12345",
  "years_of_experience": 10,
  "consultation_fee": "200.00"
}'
```

### 5️⃣ **Get All Patients**

```bash
curl -X GET http://127.0.0.1:8000/api/patients/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 6️⃣ **Get All Doctors**

```bash
curl -X GET http://127.0.0.1:8000/api/doctors/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 7️⃣ **Assign Doctor to Patient**

```bash
curl -X POST http://127.0.0.1:8000/api/mappings/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE" \
-H "Content-Type: application/json" \
-d '{
  "patient": 1,
  "doctor": 1,
  "reason_for_assignment": "Regular checkup",
  "priority": "MEDIUM",
  "appointment_date": "2024-12-01T10:00:00Z"
}'
```

### 8️⃣ **View All Assignments**

```bash
curl -X GET http://127.0.0.1:8000/api/mappings/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE"
```

### 9️⃣ **Delete an Assignment**

```bash
curl -X DELETE http://127.0.0.1:8000/api/mappings/1/ \
-H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 🔧 Troubleshooting

**"ModuleNotFoundError"**

```bash
pip install -r requirements.txt
```

**"Database connection error"**

```bash
python check_database.py
```

**"Server won't start"**

```bash
python main.py migrate
python main.py runserver
```

---

## What This API Does

- ✅ User registration and login
- ✅ Manage patients (add, view, update, delete)
- ✅ Manage doctors (add, view, update, delete)
- ✅ Assign doctors to patients
- ✅ View assignments and manage them
- ✅ JWT authentication for security

## Project Structure

```
python-code/
├── authentication/     # User login/register
├── patients/          # Patient management
├── doctors/           # Doctor management
├── mappings/          # Doctor-Patient assignments
├── main.py           # Start the server
└── requirements.txt  # Dependencies
```

---

**That's it! You now have a working healthcare API!**

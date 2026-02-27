# 🚀 Interview Management System

A RESTful API built with **Django & Django REST Framework** for managing:

* User Authentication (Register & Login)
* Candidates
* Interview Scheduling
* Interview Status Updates
* Feedback Submission

The system uses **JWT Authentication** to secure all protected endpoints.

---

# 🛠 Tech Stack

* Python 3.x
* Django
* Django REST Framework
* Simple JWT
* SQLite / PostgreSQL
* Postman

---

# 🔐 Authentication

Authentication is handled using **JWT (JSON Web Tokens)**.

Base URL:

```
http://localhost:8000/
```

---

## 👤 1️⃣ Register User

**POST**

```
/auth/register/
```

### Request Body

```json
{
    "email": "john@gmail.com",
    "first_name": "John",
    "last_name": "Vick",
    "password": "password",
    "confirm_password": "password"
}
```

### Success Response

```json
{
    "id": 1,
    "email": "john@gmail.com",
    "first_name": "John",
    "last_name": "Vick"
}
```

---

## 🔑 2️⃣ Login User

**POST**

```
/auth/token/
```

### Request Body

```json
{
    "email": "john@gmail.com",
    "password": "password"
}
```

### Response

```json
{
    "access": "your_access_token",
    "refresh": "your_refresh_token"
}
```

### Use Token in Header

```
Authorization: Bearer <access_token>
```

---

# 📌 API Endpoints

---

# 👨‍💼 Candidate Management

---

## 3️⃣ Get All Candidates

**GET**

```
/api/candidates/
```

---

## 4️⃣ Create Candidate

**POST**

```
/api/candidates/
```

```json
{
    "name": "Hamza",
    "email": "hamza@gmail.com",
    "years_of_experience": 4,
    "primary_skills": "PHP, Java, Python"
}
```

---

## 5️⃣ Delete Candidate

**DELETE**

```
/api/candidates/{id}/
```

Example:

```
/api/candidates/2/
```

---

# 🗓 Interview Management

---

## 6️⃣ Schedule Interview

**POST**

```
/api/schedule-interview/
```

```json
{
    "candidate": 1,
    "scheduled_at": "2026-03-01T10:00:00Z",
    "status": "Scheduled"
}
```

🔹 Interviewer is automatically assigned from logged-in user
🔹 Prevents duplicate scheduling at same time for same interviewer

---

## 7️⃣ Get All Interviews

**GET**

```
/api/interviews/
```

Returns:

* Candidate details
* Interviewer
* Scheduled time
* Status
* Feedback (if available)

---

## 8️⃣ Get Interview Detail

**GET**

```
/api/interviews/{id}/
```

Example:

```
/api/interviews/1/
```

---

## 9️⃣ Update Interview Status

**PUT**

```
/api/interviews/{id}/
```

```json
{
    "status": "Completed"
}
```

---

# ⭐ Feedback Management

---

## 🔟 Submit Feedback

**POST**

```
/api/submit-feedback/
```

```json
{
    "interview": 1,
    "rating": 4,
    "strengths": "Strong communication and problem solving",
    "areas_of_improvement": "Needs to improve system design skills"
}
```

### Validation Rules

* Rating must be between **1–5**
* Only **one feedback per interview**
* Interview must exist
* Interview should be marked as `Completed`

---

# 📊 Business Rules

* A candidate can only have one interview at a time.
* An interviewer cannot schedule multiple interviews at the same datetime.
* Feedback is allowed only once per interview.
* All protected endpoints require JWT authentication.

---

# ⚡ Query Optimization

* `select_related()` used for ForeignKey & OneToOne relationships
* Nested serializers for optimized responses
* Unique constraints enforced at database level

---

# ▶️ How To Run

## Clone Project:
    git clone https://github.com/AhsanRiaz9/interview-scheduler
## Run Project:
    cd interview-scheduler
## Setup Virtual Env
    python -m venv venv
## Activate Virtual Env (Linux)
    source venv/bin/activate
## Activate Virtual Env (windows)
    venv/Scripts/activate
## Install Dependencies
    pip install -r requirements.txt
## Run Migrations
    python manage.py migrate
## Run Django Project
    python manage.py runserver

Server will run at: http://localhost:8000/

# 🧪 Postman Collection

Import the file:

```
interview_management.postman_collection.json
```

Contains ready-to-use requests for:

* Register
* Login
* Candidate APIs
* Interview APIs
* Feedback APIs

---

🔮 Future Improvements

* Email verification on registration

* Role-based access control (Admin / Interviewer)

* Pagination & filtering

* Email notification on interview scheduling

---

## 🧪 Running Tests

Run all tests:

```bash
python manage.py test
```

---

## ✅ Coverage

Run tests **with coverage**:

```bash
coverage run manage.py test --verbosity=2
```

View coverage report in terminal:

```bash
coverage report
```

---

# 👨‍💻 Author

**Ahsan Riaz**
Backend Developer (Python | Django | DRF)
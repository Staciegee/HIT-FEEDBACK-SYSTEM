# Backend – HIT Feedback Management System

## 1. Overview

The backend is responsible for the business logic, data processing, authentication, database operations and API services of the HIT University-Wide Feedback Management System.

## 2. Technologies

- Python
- Django
- Django REST Framework
- PostgreSQL

## 3. Responsibilities

The backend will handle:

- User authentication and authorisation.
- Feedback submission and storage.
- Anonymous and identified feedback.
- Department management.
- Feedback allocation and management.
- Feedback responses and status tracking.
- Reporting and analytics data.

## 4. Setup Instructions

### Create a virtual environment

```powershell
python -m venv venv
```

### Activate the environment

```powershell
.\venv\Scripts\Activate.ps1
```

### Install dependencies

```powershell
pip install -r requirements.txt
```

### Configure environment variables

Create a local `.env` file using `.env.example` as a template.

Configure your PostgreSQL database credentials.

### Run database migrations

```powershell
python manage.py migrate
```

### Start the development server

```powershell
python manage.py runserver
```

Backend URL:

http://127.0.0.1:8000/

## 5. Development Guidelines

- Create feature branches before implementing functionality.
- Follow Django application structure.
- Use Django REST Framework for API development.
- Commit database migration files.
- Never commit `.env` or virtual environment files.
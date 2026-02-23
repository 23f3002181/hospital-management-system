# Hospital Management System

A comprehensive web-based Hospital Management System built with Flask (Backend) and Vue.js (Frontend). This system allows hospitals to manage patients, doctors, appointments, and treatments efficiently.

## Features

### Admin
- Dashboard with statistics (total doctors, patients, appointments)
- Manage doctors (add, update, delete, search)
- Manage patients (view, delete, search)
- View and manage all appointments
- Search functionality for doctors and patients

### Doctor
- Dashboard with daily appointments and patient statistics
- View and manage appointments
- Mark appointments as completed with diagnosis and treatment
- View patient history and medical records
- Set availability for next 7 days
- Receive monthly activity reports via email

### Patient
- Register and login
- View available departments and doctors
- Book appointments with doctors
- View and cancel appointments
- View treatment history
- Export treatment records as CSV
- Receive daily appointment reminders
- Update personal profile

### Background Jobs (Celery)
- **Daily Reminders**: Send appointment reminders every morning
- **Monthly Reports**: Generate and email monthly activity reports to doctors
- **CSV Export**: Asynchronous export of patient treatment history

## Technology Stack

### Backend
- **Flask** - Web framework
- **SQLAlchemy** - ORM
- **Flask-JWT-Extended** - Authentication
- **Flask-Bcrypt** - Password hashing
- **Redis** - Caching and message broker
- **Celery** - Background task processing
- **Flask-Mail** - Email functionality
- **SQLite** - Database

### Frontend
- **Vue.js 3** - Frontend framework
- **Vuex** - State management
- **Vue Router** - Routing
- **Axios** - HTTP client
- **Bootstrap 5** - UI framework

## Project Structure
```
hospital-management-system/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── models/
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── doctor.py
│   │   │   ├── patient.py
│   │   │   ├── department.py
│   │   │   ├── appointment.py
│   │   │   └── treatment.py
│   │   ├── routes/
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── admin.py
│   │   │   ├── doctor.py
│   │   │   ├── patient.py
│   │   │   └── appointment.py
│   │   ├── tasks/
│   │   │   ├── __init__.py
│   │   │   ├── reminders.py
│   │   │   ├── reports.py
│   │   │   └── exports.py
│   │   └── utils/
│   │       ├── __init__.py
│   │       ├── decorators.py
│   │       ├── validators.py
│   │       └── cache.py
│   ├── instance/
│   ├── exports/
│   ├── config.py
│   ├── run.py
│   ├── celery_worker.py
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   │   ├── Common/
│   │   │   ├── Admin/
│   │   │   ├── Doctor/
│   │   │   └── Patient/
│   │   ├── views/
│   │   │   ├── Admin/
│   │   │   ├── Doctor/
│   │   │   ├── Patient/
│   │   │   ├── Login.vue
│   │   │   └── Register.vue
│   │   ├── services/
│   │   ├── store/
│   │   ├── router/
│   │   ├── utils/
│   │   ├── App.vue
│   │   └── main.js
│   ├── package.json
│   └── vue.config.js
│
└── README.md
```

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+**
- **Node.js 14+** and **npm**
- **Redis Server**
- **Git**

## Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd hospital-management-system
```

### 2. Backend Setup

#### Step 1: Create Virtual Environment
```bash
cd backend
python -m venv venv
```

#### Step 2: Activate Virtual Environment

**On Windows:**
```bash
venv\Scripts\activate
```

**On macOS/Linux:**
```bash
source venv/bin/activate
```

#### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Configure Environment Variables

Create a `.env` file in the `backend/` directory:
```bash
# Flask Configuration
FLASK_APP=run.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-key-here

# Database
DATABASE_URL=sqlite:///instance/hospital.db

# Redis
REDIS_URL=redis://localhost:6379/0

# Celery
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0

# Email Configuration (Optional - for reminders and reports)
MAIL_SERVER=smtp.gmail.com
MAIL_PORT=587
MAIL_USE_TLS=true
MAIL_USERNAME=your-email@gmail.com
MAIL_PASSWORD=your-app-password
MAIL_DEFAULT_SENDER=noreply@hospital.com

# Google Chat Webhook (Optional - for reminders)
GOOGLE_CHAT_WEBHOOK_URL=your-webhook-url-here
```

#### Step 5: Initialize Database
```bash
# Create instance directory
python create_instance.py

# Initialize database and create admin user
flask init-db
flask create-admin

# Optional: Seed sample data
flask seed-data
```

**Default Admin Credentials:**
- Username: `admin`
- Password: `admin123`

### 3. Frontend Setup

#### Step 1: Navigate to Frontend Directory
```bash
cd ../frontend
```

#### Step 2: Install Dependencies
```bash
npm install
```

#### Step 3: Configure Environment (Optional)

Create `.env.local` file in `frontend/` directory:
```bash
VUE_APP_API_URL=http://localhost:5000/api
```

### 4. Redis Setup

#### Install Redis

**On Windows:**
- Download Redis from [GitHub Releases](https://github.com/microsoftarchive/redis/releases)
- Or use Docker: `docker run -d -p 6379:6379 redis`

**On macOS:**
```bash
brew install redis
brew services start redis
```

**On Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install redis-server
sudo systemctl start redis
```

#### Verify Redis is Running
```bash
redis-cli ping
```
Should return: `PONG`

## Running the Application

You need to run **4 separate terminals/processes**:

### Terminal 1: Backend (Flask)
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
python run.py
```

Backend will run on: `http://localhost:5000`

### Terminal 2: Frontend (Vue.js)
```bash
cd frontend
npm run serve
```

Frontend will run on: `http://localhost:8080`

### Terminal 3: Celery Worker
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
celery -A celery_worker.celery worker --loglevel=info
```

**On Windows, use:**
```bash
celery -A celery_worker.celery worker --loglevel=info --pool=solo
```

### Terminal 4: Celery Beat (Scheduled Tasks)
```bash
cd backend
source venv/bin/activate  # On Windows: venv\Scripts\activate
celery -A celery_worker.celery beat --loglevel=info
```

## Accessing the Application

1. Open your browser and navigate to: `http://localhost:8080`
2. Login with default credentials or register as a new patient

### Default Users

**Admin:**
- Username: `admin`
- Password: `admin123`

**Sample Doctor (if seeded):**
- Username: `doctor1`
- Password: `doctor123`

**Sample Patient (if seeded):**
- Username: `patient1`
- Password: `patient123`

## API Documentation

### Authentication Endpoints
```
POST /api/auth/register     - Register new patient
POST /api/auth/login        - User login
POST /api/auth/logout       - User logout
POST /api/auth/refresh      - Refresh access token
GET  /api/auth/me           - Get current user info
```

### Admin Endpoints
```
GET    /api/admin/statistics                    - Get dashboard statistics
GET    /api/admin/doctors                       - Get all doctors
POST   /api/admin/doctors                       - Add new doctor
PUT    /api/admin/doctors/<id>                  - Update doctor
DELETE /api/admin/doctors/<id>                  - Delete doctor
GET    /api/admin/doctors/search?q=<query>      - Search doctors
GET    /api/admin/patients                      - Get all patients
DELETE /api/admin/patients/<id>                 - Delete patient
GET    /api/admin/patients/search?q=<query>     - Search patients
GET    /api/admin/appointments                  - Get all appointments
```

### Doctor Endpoints
```
GET  /api/doctor/appointments                           - Get doctor's appointments
GET  /api/doctor/patients                               - Get assigned patients
GET  /api/doctor/patients/<id>/history                  - Get patient history
POST /api/doctor/appointments/<id>/complete             - Complete appointment
POST /api/doctor/appointments/<id>/cancel               - Cancel appointment
GET  /api/doctor/availability                           - Get availability
POST /api/doctor/availability                           - Set availability
DELETE /api/doctor/availability/<id>                    - Delete availability slot
```

### Patient Endpoints
```
GET  /api/patient/profile                               - Get profile
PUT  /api/patient/profile                               - Update profile
GET  /api/patient/departments                           - Get all departments
GET  /api/patient/doctors                               - Get all doctors
GET  /api/patient/doctors/<id>/availability             - Get doctor availability
GET  /api/patient/appointments                          - Get appointments
POST /api/patient/appointments                          - Book appointment
PUT  /api/patient/appointments/<id>/cancel              - Cancel appointment
GET  /api/patient/treatment-history                     - Get treatment history
POST /api/patient/export-treatment                      - Export treatment as CSV
GET  /api/patient/export-status/<task_id>               - Check export status
GET  /api/patient/download-export/<task_id>             - Download CSV
```

## Database Schema

### Users Table
- id, username, email, password, role, first_name, last_name, phone, is_active, created_at, updated_at

### Departments Table
- id, name, description, created_at, updated_at

### Doctors Table
- id, user_id, department_id, specialization, qualification, experience, consultation_fee, created_at, updated_at

### Patients Table
- id, user_id, age, gender, address, blood_group, medical_history, allergies, created_at, updated_at

### Appointments Table
- id, patient_id, doctor_id, date, time, status, notes, created_at, updated_at

### Treatments Table
- id, appointment_id, diagnosis, prescription, notes, next_visit, created_at, updated_at

### Doctor Availability Table
- id, doctor_id, date, start_time, end_time, is_booked, created_at

## Background Jobs Schedule

### Daily Reminders
- **Schedule**: Every day at 8:00 AM
- **Function**: Sends appointment reminders to patients
- **Method**: Google Chat Webhook or Email

### Monthly Reports
- **Schedule**: 1st day of every month at 9:00 AM
- **Function**: Generates and emails activity reports to doctors
- **Format**: HTML email with statistics and treatment details

## Troubleshooting

### Backend Issues

**Issue: Database not found**
```bash
# Solution: Initialize database
flask init-db
```

**Issue: Admin user not found**
```bash
# Solution: Create admin user
flask create-admin
```

**Issue: Redis connection failed**
```bash
# Solution: Start Redis server
redis-server
```

### Frontend Issues

**Issue: API connection refused**
```bash
# Solution: Ensure backend is running on port 5000
# Check backend/.env file for correct configuration
```

**Issue: CORS errors**
```bash
# Solution: Verify CORS configuration in backend/app/__init__.py
# Ensure frontend URL is allowed in CORS settings
```

### Celery Issues

**Issue: Celery worker not starting**
```bash
# Solution on Windows: Use --pool=solo flag
celery -A celery_worker.celery worker --pool=solo --loglevel=info
```

**Issue: Tasks not executing**
```bash
# Solution: Verify Redis is running
redis-cli ping

# Check Celery Beat is running for scheduled tasks
```

## Development Commands

### Backend Commands
```bash
# Create database tables
flask init-db

# Create admin user
flask create-admin

# Seed sample data
flask seed-data

# Run migrations (if using Flask-Migrate)
flask db init
flask db migrate -m "Initial migration"
flask db upgrade

# Run Flask shell
flask shell
```

### Frontend Commands
```bash
# Start development server
npm run serve

# Build for production
npm run build

# Lint and fix files
npm run lint
```

### Celery Commands
```bash
# Start Celery worker
celery -A celery_worker.celery worker --loglevel=info

# Start Celery Beat scheduler
celery -A celery_worker.celery beat --loglevel=info

# Monitor Celery tasks (Flower)
pip install flower
celery -A celery_worker.celery flower
# Access at: http://localhost:5555
```

## Testing

### Backend Testing
```bash
cd backend
pytest
```

### Frontend Testing
```bash
cd frontend
npm run test:unit
```

## Production Deployment

### Backend Deployment

1. **Set environment to production**
```bash
export FLASK_ENV=production
```

2. **Use production database** (PostgreSQL recommended)
```bash
export DATABASE_URL=postgresql://user:password@localhost/hospital_db
```

3. **Use production-grade server** (Gunicorn)
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

4. **Configure Nginx** as reverse proxy

### Frontend Deployment

1. **Build production bundle**
```bash
npm run build
```

2. **Deploy dist folder** to web server (Nginx, Apache, etc.)

### Redis and Celery in Production

1. Use Redis with persistence enabled
2. Use Celery with proper monitoring (Flower)
3. Configure supervisord to manage Celery workers
4. Set up proper logging

## Security Considerations

- Change default admin credentials immediately
- Use strong SECRET_KEY and JWT_SECRET_KEY in production
- Enable HTTPS in production
- Configure CORS properly for production domain
- Use environment variables for sensitive data
- Implement rate limiting for API endpoints
- Regular security updates for dependencies

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please create an issue in the repository.

## Acknowledgments

- Flask Framework
- Vue.js Framework
- Bootstrap
- Celery
- Redis

---

**Version:** 1.0.0  
**Last Updated:** December 2024
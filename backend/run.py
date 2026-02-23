#!/usr/bin/env python3
"""
Hospital Management System - Main Application Runner
This script initializes the database and starts the Flask server
"""
from app import create_app, db, bcrypt
from app.models.user import User
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.department import Department
from app.models.appointment import Appointment
from app.models.treatment import Treatment
import os
import sys

def create_directories():
    """Create necessary directories if they don't exist"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    directories = [
        os.path.join(base_dir, 'instance'),
        os.path.join(base_dir, 'exports', 'csv'),
        os.path.join(base_dir, 'uploads'),
        os.path.join(base_dir, 'logs')
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

def initialize_database(app):
    """Initialize database with tables and default data"""
    with app.app_context():
        # Create all tables
        db.create_all()
        
        # Create admin user if not exists
        admin = User.query.filter_by(username='admin').first()
        if not admin:
            admin = User(
                username='admin',
                email='admin@hospital.com',
                password=bcrypt.generate_password_hash('admin123').decode('utf-8'),
                role='admin',
                first_name='Admin',
                last_name='User',
                phone='0000000000',
                is_active=True
            )
            db.session.add(admin)
            db.session.commit()
            print('✓ Admin user created (Username: admin, Password: admin123)')
        
        # Create default departments if they don't exist
        departments_data = [
            {'name': 'Cardiology', 'description': 'Heart and cardiovascular system'},
            {'name': 'Dermatology', 'description': 'Skin, hair, and nails'},
            {'name': 'Neurology', 'description': 'Brain and nervous system'},
            {'name': 'Orthopedics', 'description': 'Bones, joints, and muscles'},
            {'name': 'Pediatrics', 'description': 'Children\'s health'},
            {'name': 'Psychiatry', 'description': 'Mental health'},
            {'name': 'General Medicine', 'description': 'General medical care'}
        ]
        
        departments_created = False
        for dept_data in departments_data:
            dept = Department.query.filter_by(name=dept_data['name']).first()
            if not dept:
                dept = Department(**dept_data)
                db.session.add(dept)
                departments_created = True
        
        if departments_created:
            db.session.commit()
            print('✓ Default departments created')

# Create Flask app
app = create_app(os.getenv('FLASK_ENV') or 'development')

# Initialize on first run
try:
    print("Initializing Hospital Management System...")
    create_directories()
    initialize_database(app)
    print("✓ Initialization complete!\n")
except Exception as e:
    print(f"Note: {str(e)}")
    pass

@app.shell_context_processor
def make_shell_context():
    """Make database models available in Flask shell"""
    return {
        'db': db,
        'User': User,
        'Doctor': Doctor,
        'Patient': Patient,
        'Department': Department,
        'Appointment': Appointment,
        'Treatment': Treatment
    }

@app.cli.command()
def init_db():
    """Initialize the database"""
    create_directories()
    db.create_all()
    print('✓ Database initialized!')

@app.cli.command()
def create_admin():
    """Create admin user"""
    # Check if admin already exists
    admin = User.query.filter_by(username='admin').first()
    if admin:
        print('Admin user already exists!')
        return
    
    # Create admin user
    admin = User(
        username='admin',
        email='admin@hospital.com',
        password=bcrypt.generate_password_hash('admin123').decode('utf-8'),
        role='admin',
        first_name='Admin',
        last_name='User',
        phone='0000000000',
        is_active=True
    )
    
    db.session.add(admin)
    db.session.commit()
    print('✓ Admin user created successfully!')
    print('Username: admin')
    print('Password: admin123')

@app.cli.command()
def seed_data():
    """Seed database with sample data"""
    # Create sample doctors
    cardiology_dept = Department.query.filter_by(name='Cardiology').first()
    dermatology_dept = Department.query.filter_by(name='Dermatology').first()
    
    # Doctor 1
    doctor1_user = User.query.filter_by(username='doctor1').first()
    if not doctor1_user:
        doctor1_user = User(
            username='doctor1',
            email='doctor1@hospital.com',
            password=bcrypt.generate_password_hash('doctor123').decode('utf-8'),
            role='doctor',
            first_name='John',
            last_name='Smith',
            phone='1234567890',
            is_active=True
        )
        db.session.add(doctor1_user)
        db.session.flush()
        
        doctor1 = Doctor(
            user_id=doctor1_user.id,
            department_id=cardiology_dept.id if cardiology_dept else 1,
            specialization='Cardiology',
            qualification='MD, MBBS, Cardiology',
            experience=10,
            consultation_fee=500
        )
        db.session.add(doctor1)
        print('✓ Created doctor: Dr. John Smith (Cardiology)')
    
    # Doctor 2
    doctor2_user = User.query.filter_by(username='doctor2').first()
    if not doctor2_user:
        doctor2_user = User(
            username='doctor2',
            email='doctor2@hospital.com',
            password=bcrypt.generate_password_hash('doctor123').decode('utf-8'),
            role='doctor',
            first_name='Sarah',
            last_name='Johnson',
            phone='1234567891',
            is_active=True
        )
        db.session.add(doctor2_user)
        db.session.flush()
        
        doctor2 = Doctor(
            user_id=doctor2_user.id,
            department_id=dermatology_dept.id if dermatology_dept else 2,
            specialization='Dermatology',
            qualification='MD, MBBS, Dermatology',
            experience=8,
            consultation_fee=450
        )
        db.session.add(doctor2)
        print('✓ Created doctor: Dr. Sarah Johnson (Dermatology)')
    
    # Sample patient
    patient1_user = User.query.filter_by(username='patient1').first()
    if not patient1_user:
        patient1_user = User(
            username='patient1',
            email='patient1@hospital.com',
            password=bcrypt.generate_password_hash('patient123').decode('utf-8'),
            role='patient',
            first_name='Alice',
            last_name='Williams',
            phone='9876543210',
            is_active=True
        )
        db.session.add(patient1_user)
        db.session.flush()
        
        patient1 = Patient(
            user_id=patient1_user.id,
            age=30,
            gender='female',
            address='123 Main Street, City',
            blood_group='O+'
        )
        db.session.add(patient1)
        print('✓ Created patient: Alice Williams')
    
    db.session.commit()
    print('\n✓ Sample data seeded successfully!')
    print('\nSample Credentials:')
    print('  Doctor: doctor1 / doctor123')
    print('  Doctor: doctor2 / doctor123')
    print('  Patient: patient1 / patient123')

if __name__ == '__main__':
    # Run without reloader to avoid initialization issues
    app.run(debug=True, host='0.0.0.0', port=5000, use_reloader=False)
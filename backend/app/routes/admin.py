from flask import Blueprint, request, jsonify
from app import db, bcrypt
from app.models.user import User
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.department import Department
from app.models.appointment import Appointment
from app.utils.decorators import admin_required
from flask_jwt_extended import jwt_required
from sqlalchemy import func

bp = Blueprint('admin', __name__)

# Statistics
@bp.route('/statistics', methods=['GET'])
@jwt_required()
@admin_required
def get_statistics():
    """Get dashboard statistics"""
    try:
        total_doctors = Doctor.query.count()
        total_patients = Patient.query.count()
        total_appointments = Appointment.query.count()
        
        return jsonify({
            'totalDoctors': total_doctors,
            'totalPatients': total_patients,
            'totalAppointments': total_appointments
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch statistics: {str(e)}'}), 500


# Doctor Management
@bp.route('/doctors', methods=['GET'])
@jwt_required()
@admin_required
def get_doctors():
    """Get all doctors"""
    try:
        doctors = Doctor.query.all()
        return jsonify([doctor.to_dict() for doctor in doctors]), 200
    except Exception as e:
        return jsonify({'message': f'Failed to fetch doctors: {str(e)}'}), 500


@bp.route('/doctors', methods=['POST'])
@jwt_required()
@admin_required
def add_doctor():
    """Add new doctor"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['username', 'email', 'password', 'firstName', 'lastName', 
                          'phone', 'specialization', 'qualification', 'experience']
        for field in required_fields:
            if field not in data:
                return jsonify({'message': f'{field} is required'}), 400
        
        # Check if username exists
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'message': 'Username already exists'}), 400
        
        # Check if email exists
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'message': 'Email already exists'}), 400
        
        # Get or create department
        department = Department.query.filter_by(name=data['specialization']).first()
        if not department:
            department = Department(
                name=data['specialization'],
                description=f"{data['specialization']} department"
            )
            db.session.add(department)
            db.session.flush()
        
        # Create user
        hashed_password = bcrypt.generate_password_hash(data['password']).decode('utf-8')
        user = User(
            username=data['username'],
            email=data['email'],
            password=hashed_password,
            role='doctor',
            first_name=data['firstName'],
            last_name=data['lastName'],
            phone=data['phone'],
            is_active=data.get('isActive', True)
        )
        
        db.session.add(user)
        db.session.flush()
        
        # Create doctor profile
        doctor = Doctor(
            user_id=user.id,
            department_id=department.id,
            specialization=data['specialization'],
            qualification=data['qualification'],
            experience=data['experience']
        )
        
        db.session.add(doctor)
        db.session.commit()
        
        return jsonify({
            'message': 'Doctor added successfully',
            'doctor': doctor.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to add doctor: {str(e)}'}), 500


@bp.route('/doctors/<int:doctor_id>', methods=['PUT'])
@jwt_required()
@admin_required
def update_doctor(doctor_id):
    """Update doctor information"""
    try:
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return jsonify({'message': 'Doctor not found'}), 404
        
        data = request.get_json()
        user = doctor.user
        
        # Update user information
        if 'firstName' in data:
            user.first_name = data['firstName']
        if 'lastName' in data:
            user.last_name = data['lastName']
        if 'email' in data:
            user.email = data['email']
        if 'phone' in data:
            user.phone = data['phone']
        if 'isActive' in data:
            user.is_active = data['isActive']
        
        # Update doctor information
        if 'specialization' in data:
            doctor.specialization = data['specialization']
        if 'qualification' in data:
            doctor.qualification = data['qualification']
        if 'experience' in data:
            doctor.experience = data['experience']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Doctor updated successfully',
            'doctor': doctor.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to update doctor: {str(e)}'}), 500


@bp.route('/doctors/<int:doctor_id>', methods=['DELETE'])
@jwt_required()
@admin_required
def delete_doctor(doctor_id):
    """Delete doctor"""
    try:
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return jsonify({'message': 'Doctor not found'}), 404
        
        user = doctor.user
        db.session.delete(doctor)
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'Doctor deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to delete doctor: {str(e)}'}), 500


@bp.route('/doctors/search', methods=['GET'])
@jwt_required()
@admin_required
def search_doctors():
    """Search doctors by name or specialization"""
    try:
        query = request.args.get('q', '')
        
        doctors = Doctor.query.join(User).filter(
            db.or_(
                User.first_name.ilike(f'%{query}%'),
                User.last_name.ilike(f'%{query}%'),
                Doctor.specialization.ilike(f'%{query}%')
            )
        ).all()
        
        return jsonify([doctor.to_dict() for doctor in doctors]), 200
        
    except Exception as e:
        return jsonify({'message': f'Search failed: {str(e)}'}), 500


# Patient Management
@bp.route('/patients', methods=['GET'])
@jwt_required()
@admin_required
def get_patients():
    """Get all patients"""
    try:
        patients = Patient.query.all()
        return jsonify([patient.to_dict() for patient in patients]), 200
    except Exception as e:
        return jsonify({'message': f'Failed to fetch patients: {str(e)}'}), 500


@bp.route('/patients/<int:patient_id>', methods=['DELETE'])
@jwt_required()
@admin_required
def delete_patient(patient_id):
    """Delete patient"""
    try:
        patient = Patient.query.get(patient_id)
        if not patient:
            return jsonify({'message': 'Patient not found'}), 404
        
        user = patient.user
        db.session.delete(patient)
        db.session.delete(user)
        db.session.commit()
        
        return jsonify({'message': 'Patient deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to delete patient: {str(e)}'}), 500


@bp.route('/patients/search', methods=['GET'])
@jwt_required()
@admin_required
def search_patients():
    """Search patients by name, ID, or contact"""
    try:
        query = request.args.get('q', '')
        
        patients = Patient.query.join(User).filter(
            db.or_(
                User.first_name.ilike(f'%{query}%'),
                User.last_name.ilike(f'%{query}%'),
                User.phone.ilike(f'%{query}%'),
                User.email.ilike(f'%{query}%'),
                Patient.id == int(query) if query.isdigit() else False
            )
        ).all()
        
        return jsonify([patient.to_dict() for patient in patients]), 200
        
    except Exception as e:
        return jsonify({'message': f'Search failed: {str(e)}'}), 500


# Appointments Management
@bp.route('/appointments', methods=['GET'])
@jwt_required()
@admin_required
def get_all_appointments():
    """Get all appointments"""
    try:
        appointments = Appointment.query.all()
        return jsonify([apt.to_dict(include_details=True) for apt in appointments]), 200
    except Exception as e:
        return jsonify({'message': f'Failed to fetch appointments: {str(e)}'}), 500
from flask import Blueprint, request, jsonify, send_file
from app import db
from app.models.user import User
from app.models.patient import Patient
from app.models.doctor import Doctor, DoctorAvailability
from app.models.department import Department
from app.models.appointment import Appointment, AppointmentStatus
from app.models.treatment import Treatment
from app.utils.decorators import patient_required
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, date, timedelta
from app.tasks.exports import export_treatment_history
import os

bp = Blueprint('patient', __name__)

# Dashboard and Profile
@bp.route('/profile', methods=['GET'])
@jwt_required()
@patient_required
def get_profile():
    """Get patient profile"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        return jsonify(patient.to_dict()), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch profile: {str(e)}'}), 500


@bp.route('/profile', methods=['PUT'])
@jwt_required()
@patient_required
def update_profile():
    """Update patient profile"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        data = request.get_json()
        
        # Update user information
        if 'firstName' in data:
            user.first_name = data['firstName']
        if 'lastName' in data:
            user.last_name = data['lastName']
        if 'email' in data:
            user.email = data['email']
        if 'phone' in data:
            user.phone = data['phone']
        
        # Update patient information
        if 'age' in data:
            patient.age = data['age']
        if 'gender' in data:
            patient.gender = data['gender']
        if 'address' in data:
            patient.address = data['address']
        
        db.session.commit()
        
        return jsonify({
            'message': 'Profile updated successfully',
            'patient': patient.to_dict()
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to update profile: {str(e)}'}), 500


# Departments
@bp.route('/departments', methods=['GET'])
@jwt_required()
@patient_required
def get_departments():
    """Get all departments"""
    try:
        departments = Department.query.all()
        return jsonify([dept.to_dict() for dept in departments]), 200
    except Exception as e:
        return jsonify({'message': f'Failed to fetch departments: {str(e)}'}), 500


# Doctors
@bp.route('/doctors', methods=['GET'])
@jwt_required()
@patient_required
def get_doctors():
    """Get all available doctors, optionally filtered by specialization"""
    try:
        specialization = request.args.get('specialization')
        
        query = Doctor.query.join(User).filter(User.is_active == True)
        
        if specialization:
            query = query.filter(Doctor.specialization == specialization)
        
        doctors = query.all()
        
        return jsonify([doctor.to_dict() for doctor in doctors]), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch doctors: {str(e)}'}), 500


@bp.route('/doctors/<int:doctor_id>/availability', methods=['GET'])
@jwt_required()
@patient_required
def get_doctor_availability(doctor_id):
    """Get doctor's availability for next 7 days"""
    try:
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return jsonify({'message': 'Doctor not found'}), 404
        
        # Get availability for next 7 days
        today = date.today()
        end_date = today + timedelta(days=7)
        
        availability = DoctorAvailability.query.filter(
            DoctorAvailability.doctor_id == doctor_id,
            DoctorAvailability.date >= today,
            DoctorAvailability.date <= end_date,
            DoctorAvailability.is_booked == False
        ).order_by(DoctorAvailability.date, DoctorAvailability.start_time).all()
        
        # Group by date
        availability_by_date = {}
        for slot in availability:
            date_str = slot.date.isoformat()
            if date_str not in availability_by_date:
                availability_by_date[date_str] = []
            availability_by_date[date_str].append(slot.to_dict())
        
        return jsonify(availability_by_date), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch availability: {str(e)}'}), 500


# Appointments
@bp.route('/appointments', methods=['GET'])
@jwt_required()
@patient_required
def get_appointments():
    """Get patient's appointments"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        appointments = Appointment.query.filter_by(patient_id=patient.id).order_by(
            Appointment.date.desc(), Appointment.time.desc()
        ).all()
        
        return jsonify([apt.to_dict(include_details=True) for apt in appointments]), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch appointments: {str(e)}'}), 500


@bp.route('/appointments', methods=['POST'])
@jwt_required()
@patient_required
def book_appointment():
    """Book a new appointment"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        data = request.get_json()
        
        # Validate required fields
        if 'doctor_id' not in data or 'date' not in data or 'time' not in data:
            return jsonify({'message': 'Doctor, date, and time are required'}), 400
        
        doctor_id = data['doctor_id']
        appointment_date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        appointment_time = datetime.strptime(data['time'], '%H:%M').time()
        
        # Validate doctor exists
        doctor = Doctor.query.get(doctor_id)
        if not doctor:
            return jsonify({'message': 'Doctor not found'}), 404
        
        # Check if date is in future
        if appointment_date < date.today():
            return jsonify({'message': 'Cannot book appointments for past dates'}), 400
        
        # Check if doctor is available at this time
        availability = DoctorAvailability.query.filter_by(
            doctor_id=doctor_id,
            date=appointment_date,
            start_time=appointment_time,
            is_booked=False
        ).first()
        
        if not availability:
            return jsonify({'message': 'Selected time slot is not available'}), 400
        
        # Check for conflicting appointments (prevent double booking)
        existing_appointment = Appointment.query.filter_by(
            doctor_id=doctor_id,
            date=appointment_date,
            time=appointment_time,
            status=AppointmentStatus.BOOKED
        ).first()
        
        if existing_appointment:
            return jsonify({'message': 'This time slot is already booked'}), 400
        
        # Create appointment
        appointment = Appointment(
            patient_id=patient.id,
            doctor_id=doctor_id,
            date=appointment_date,
            time=appointment_time,
            status=AppointmentStatus.BOOKED,
            notes=data.get('notes', '')
        )
        
        # Mark availability slot as booked
        availability.is_booked = True
        
        db.session.add(appointment)
        db.session.commit()
        
        return jsonify({
            'message': 'Appointment booked successfully',
            'appointment': appointment.to_dict(include_details=True)
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to book appointment: {str(e)}'}), 500


@bp.route('/appointments/<int:appointment_id>/cancel', methods=['PUT'])
@jwt_required()
@patient_required
def cancel_appointment(appointment_id):
    """Cancel an appointment"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            return jsonify({'message': 'Appointment not found'}), 404
        
        # Verify this appointment belongs to this patient
        if appointment.patient_id != patient.id:
            return jsonify({'message': 'Unauthorized access to appointment'}), 403
        
        if appointment.status != AppointmentStatus.BOOKED:
            return jsonify({'message': 'Only booked appointments can be cancelled'}), 400
        
        # Update appointment status
        appointment.status = AppointmentStatus.CANCELLED
        
        # Free up the availability slot
        availability = DoctorAvailability.query.filter_by(
            doctor_id=appointment.doctor_id,
            date=appointment.date,
            start_time=appointment.time
        ).first()
        
        if availability:
            availability.is_booked = False
        
        db.session.commit()
        
        return jsonify({
            'message': 'Appointment cancelled successfully',
            'appointment': appointment.to_dict(include_details=True)
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to cancel appointment: {str(e)}'}), 500


# Treatment History
@bp.route('/treatment-history', methods=['GET'])
@jwt_required()
@patient_required
def get_treatment_history():
    """Get patient's treatment history"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        # Get all completed appointments with treatments
        appointments = Appointment.query.filter_by(
            patient_id=patient.id,
            status=AppointmentStatus.COMPLETED
        ).order_by(Appointment.date.desc()).all()
        
        treatments = []
        for apt in appointments:
            if apt.treatment:
                treatment_data = apt.treatment.to_dict()
                treatments.append(treatment_data)
        
        return jsonify(treatments), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch treatment history: {str(e)}'}), 500


# Export Treatment History
@bp.route('/export-treatment', methods=['POST'])
@jwt_required()
@patient_required
def export_treatment():
    """Trigger async export of treatment history as CSV"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        patient = user.patient
        
        if not patient:
            return jsonify({'message': 'Patient profile not found'}), 404
        
        # Trigger Celery task
        task = export_treatment_history.delay(patient.id)
        
        return jsonify({
            'message': 'Export started',
            'task_id': task.id
        }), 202
        
    except Exception as e:
        return jsonify({'message': f'Failed to start export: {str(e)}'}), 500


@bp.route('/export-status/<task_id>', methods=['GET'])
@jwt_required()
@patient_required
def check_export_status(task_id):
    """Check status of export task"""
    try:
        from app.tasks.exports import export_treatment_history
        task = export_treatment_history.AsyncResult(task_id)
        
        if task.state == 'PENDING':
            response = {
                'status': 'pending',
                'message': 'Task is pending'
            }
        elif task.state == 'SUCCESS':
            response = {
                'status': 'completed',
                'message': 'Export completed',
                'result': task.result
            }
        elif task.state == 'FAILURE':
            response = {
                'status': 'failed',
                'message': str(task.info)
            }
        else:
            response = {
                'status': task.state.lower(),
                'message': f'Task is {task.state.lower()}'
            }
        
        return jsonify(response), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to check status: {str(e)}'}), 500


@bp.route('/download-export/<task_id>', methods=['GET'])
@jwt_required()
@patient_required
def download_export(task_id):
    """Download exported CSV file"""
    try:
        # Get file path from task result
        from app.tasks.exports import export_treatment_history
        task = export_treatment_history.AsyncResult(task_id)
        
        if task.state != 'SUCCESS':
            return jsonify({'message': 'Export not ready'}), 400
        
        file_path = task.result.get('file_path')
        
        if not file_path or not os.path.exists(file_path):
            return jsonify({'message': 'File not found'}), 404
        
        return send_file(
            file_path,
            mimetype='text/csv',
            as_attachment=True,
            download_name='treatment_history.csv'
        )
        
    except Exception as e:
        return jsonify({'message': f'Failed to download file: {str(e)}'}), 500
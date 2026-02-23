from flask import Blueprint, request, jsonify
from app import db
from app.models.user import User
from app.models.doctor import Doctor, DoctorAvailability
from app.models.patient import Patient
from app.models.appointment import Appointment, AppointmentStatus
from app.models.treatment import Treatment
from app.utils.decorators import doctor_required
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, date, time, timedelta
from sqlalchemy import func

bp = Blueprint('doctor', __name__)

# Dashboard and Statistics
@bp.route('/appointments', methods=['GET'])
@jwt_required()
@doctor_required
def get_appointments():
    """Get doctor's appointments"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        # Get all appointments for this doctor
        appointments = Appointment.query.filter_by(doctor_id=doctor.id).all()
        
        return jsonify([apt.to_dict(include_details=True) for apt in appointments]), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch appointments: {str(e)}'}), 500


@bp.route('/patients', methods=['GET'])
@jwt_required()
@doctor_required
def get_patients():
    """Get list of patients assigned to doctor"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        # Get unique patients who have appointments with this doctor
        patient_ids = db.session.query(Appointment.patient_id).filter(
            Appointment.doctor_id == doctor.id
        ).distinct().all()
        
        patients = []
        for (patient_id,) in patient_ids:
            patient = Patient.query.get(patient_id)
            if patient:
                patient_data = patient.to_dict()
                # Get last visit date
                last_appointment = Appointment.query.filter_by(
                    patient_id=patient_id,
                    doctor_id=doctor.id,
                    status=AppointmentStatus.COMPLETED
                ).order_by(Appointment.date.desc()).first()
                
                patient_data['lastVisit'] = last_appointment.date.isoformat() if last_appointment else None
                patients.append(patient_data)
        
        return jsonify(patients), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch patients: {str(e)}'}), 500


@bp.route('/patients/<int:patient_id>/history', methods=['GET'])
@jwt_required()
@doctor_required
def get_patient_history(patient_id):
    """Get patient's treatment history"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        patient = Patient.query.get(patient_id)
        if not patient:
            return jsonify({'message': 'Patient not found'}), 404
        
        # Get all completed appointments with treatments
        appointments = Appointment.query.filter_by(
            patient_id=patient_id,
            status=AppointmentStatus.COMPLETED
        ).order_by(Appointment.date.desc()).all()
        
        treatments = []
        for apt in appointments:
            if apt.treatment:
                treatment_data = apt.treatment.to_dict()
                treatments.append(treatment_data)
        
        return jsonify({
            'patient': patient.to_dict(),
            'treatments': treatments
        }), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch patient history: {str(e)}'}), 500


# Appointment Management
@bp.route('/appointments/<int:appointment_id>/complete', methods=['POST'])
@jwt_required()
@doctor_required
def complete_appointment(appointment_id):
    """Mark appointment as completed and add treatment details"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            return jsonify({'message': 'Appointment not found'}), 404
        
        # Verify this appointment belongs to this doctor
        if appointment.doctor_id != doctor.id:
            return jsonify({'message': 'Unauthorized access to appointment'}), 403
        
        if appointment.status != AppointmentStatus.BOOKED:
            return jsonify({'message': 'Appointment is not in booked status'}), 400
        
        data = request.get_json()
        
        # Validate required fields
        if 'diagnosis' not in data or 'prescription' not in data:
            return jsonify({'message': 'Diagnosis and prescription are required'}), 400
        
        # Update appointment status
        appointment.status = AppointmentStatus.COMPLETED
        
        # Create treatment record
        treatment = Treatment(
            appointment_id=appointment.id,
            diagnosis=data['diagnosis'],
            prescription=data['prescription'],
            notes=data.get('notes', ''),
            next_visit=datetime.strptime(data['nextVisit'], '%Y-%m-%d').date() if data.get('nextVisit') else None
        )
        
        db.session.add(treatment)
        db.session.commit()
        
        return jsonify({
            'message': 'Appointment completed successfully',
            'appointment': appointment.to_dict(include_details=True)
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to complete appointment: {str(e)}'}), 500


@bp.route('/appointments/<int:appointment_id>/cancel', methods=['POST'])
@jwt_required()
@doctor_required
def cancel_appointment(appointment_id):
    """Cancel an appointment"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            return jsonify({'message': 'Appointment not found'}), 404
        
        # Verify this appointment belongs to this doctor
        if appointment.doctor_id != doctor.id:
            return jsonify({'message': 'Unauthorized access to appointment'}), 403
        
        if appointment.status != AppointmentStatus.BOOKED:
            return jsonify({'message': 'Only booked appointments can be cancelled'}), 400
        
        appointment.status = AppointmentStatus.CANCELLED
        db.session.commit()
        
        return jsonify({
            'message': 'Appointment cancelled successfully',
            'appointment': appointment.to_dict(include_details=True)
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to cancel appointment: {str(e)}'}), 500


# Availability Management
@bp.route('/availability', methods=['GET'])
@jwt_required()
@doctor_required
def get_availability():
    """Get doctor's availability"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        # Get availability for next 7 days
        today = date.today()
        end_date = today + timedelta(days=7)
        
        availability = DoctorAvailability.query.filter(
            DoctorAvailability.doctor_id == doctor.id,
            DoctorAvailability.date >= today,
            DoctorAvailability.date <= end_date
        ).order_by(DoctorAvailability.date, DoctorAvailability.start_time).all()
        
        return jsonify([slot.to_dict() for slot in availability]), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch availability: {str(e)}'}), 500


@bp.route('/availability', methods=['POST'])
@jwt_required()
@doctor_required
def set_availability():
    """Set doctor's availability"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        data = request.get_json()
        
        # Validate required fields
        if 'date' not in data or 'startTime' not in data or 'endTime' not in data:
            return jsonify({'message': 'Date, start time, and end time are required'}), 400
        
        # Parse data
        availability_date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        start_time = datetime.strptime(data['startTime'], '%H:%M').time()
        end_time = datetime.strptime(data['endTime'], '%H:%M').time()
        slot_duration = int(data.get('slotDuration', 30))  # minutes
        
        # Validate date is in future
        if availability_date < date.today():
            return jsonify({'message': 'Cannot set availability for past dates'}), 400
        
        # Validate time range
        if start_time >= end_time:
            return jsonify({'message': 'End time must be after start time'}), 400
        
        # Generate time slots
        current_time = datetime.combine(availability_date, start_time)
        end_datetime = datetime.combine(availability_date, end_time)
        
        slots_created = 0
        while current_time < end_datetime:
            slot_end = current_time + timedelta(minutes=slot_duration)
            
            if slot_end.time() <= end_time:
                # Check if slot already exists
                existing_slot = DoctorAvailability.query.filter_by(
                    doctor_id=doctor.id,
                    date=availability_date,
                    start_time=current_time.time()
                ).first()
                
                if not existing_slot:
                    slot = DoctorAvailability(
                        doctor_id=doctor.id,
                        date=availability_date,
                        start_time=current_time.time(),
                        end_time=slot_end.time(),
                        is_booked=False
                    )
                    db.session.add(slot)
                    slots_created += 1
            
            current_time = slot_end
        
        db.session.commit()
        
        return jsonify({
            'message': f'Availability set successfully. {slots_created} slots created.',
            'slots_created': slots_created
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to set availability: {str(e)}'}), 500


@bp.route('/availability/<int:slot_id>', methods=['DELETE'])
@jwt_required()
@doctor_required
def delete_availability_slot(slot_id):
    """Delete an availability slot"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        doctor = user.doctor
        
        if not doctor:
            return jsonify({'message': 'Doctor profile not found'}), 404
        
        slot = DoctorAvailability.query.get(slot_id)
        if not slot:
            return jsonify({'message': 'Availability slot not found'}), 404
        
        # Verify this slot belongs to this doctor
        if slot.doctor_id != doctor.id:
            return jsonify({'message': 'Unauthorized access to slot'}), 403
        
        # Check if slot is booked
        if slot.is_booked:
            return jsonify({'message': 'Cannot delete booked slot'}), 400
        
        db.session.delete(slot)
        db.session.commit()
        
        return jsonify({'message': 'Availability slot deleted successfully'}), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to delete slot: {str(e)}'}), 500
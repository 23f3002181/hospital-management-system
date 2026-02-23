from flask import Blueprint, request, jsonify
from app import db
from app.models.appointment import Appointment, AppointmentStatus
from app.models.doctor import Doctor
from app.models.patient import Patient
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models.user import User
from datetime import datetime

bp = Blueprint('appointment', __name__)

@bp.route('/<int:appointment_id>', methods=['GET'])
@jwt_required()
def get_appointment(appointment_id):
    """Get appointment details"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            return jsonify({'message': 'Appointment not found'}), 404
        
        # Check authorization based on role
        if user.role == 'patient':
            if appointment.patient.user_id != user.id:
                return jsonify({'message': 'Unauthorized access'}), 403
        elif user.role == 'doctor':
            if appointment.doctor.user_id != user.id:
                return jsonify({'message': 'Unauthorized access'}), 403
        # Admin can access all appointments
        
        return jsonify(appointment.to_dict(include_details=True)), 200
        
    except Exception as e:
        return jsonify({'message': f'Failed to fetch appointment: {str(e)}'}), 500


@bp.route('/<int:appointment_id>/reschedule', methods=['PUT'])
@jwt_required()
def reschedule_appointment(appointment_id):
    """Reschedule an appointment"""
    try:
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        appointment = Appointment.query.get(appointment_id)
        if not appointment:
            return jsonify({'message': 'Appointment not found'}), 404
        
        # Only patient can reschedule
        if user.role != 'patient' or appointment.patient.user_id != user.id:
            return jsonify({'message': 'Unauthorized access'}), 403
        
        if appointment.status != AppointmentStatus.BOOKED:
            return jsonify({'message': 'Only booked appointments can be rescheduled'}), 400
        
        data = request.get_json()
        
        if 'date' not in data or 'time' not in data:
            return jsonify({'message': 'Date and time are required'}), 400
        
        new_date = datetime.strptime(data['date'], '%Y-%m-%d').date()
        new_time = datetime.strptime(data['time'], '%H:%M').time()
        
        # Check if new time slot is available
        conflicting_appointment = Appointment.query.filter_by(
            doctor_id=appointment.doctor_id,
            date=new_date,
            time=new_time,
            status=AppointmentStatus.BOOKED
        ).first()
        
        if conflicting_appointment and conflicting_appointment.id != appointment_id:
            return jsonify({'message': 'Selected time slot is not available'}), 400
        
        # Update appointment
        appointment.date = new_date
        appointment.time = new_time
        
        db.session.commit()
        
        return jsonify({
            'message': 'Appointment rescheduled successfully',
            'appointment': appointment.to_dict(include_details=True)
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': f'Failed to reschedule appointment: {str(e)}'}), 500
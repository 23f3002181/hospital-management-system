from celery import shared_task
from app.models.appointment import Appointment, AppointmentStatus
from datetime import date, datetime
import requests
from flask_mail import Message
from app import mail
import os

@shared_task
def send_daily_reminders():
    """
    Scheduled task to send daily reminders to patients
    Runs every morning to remind patients of their appointments
    """
    from app import create_app, db
    
    app = create_app()
    
    with app.app_context():
        try:
            today = date.today()
            
            # Get all booked appointments for today
            appointments = Appointment.query.filter_by(
                date=today,
                status=AppointmentStatus.BOOKED
            ).all()
            
            reminders_sent = 0
            
            for appointment in appointments:
                patient = appointment.patient
                doctor = appointment.doctor
                
                # Prepare reminder message
                message = (
                    f"Hello {patient.user.first_name},\n\n"
                    f"This is a reminder for your appointment today:\n"
                    f"Doctor: Dr. {doctor.user.first_name} {doctor.user.last_name}\n"
                    f"Specialization: {doctor.specialization}\n"
                    f"Time: {appointment.time.strftime('%I:%M %p')}\n\n"
                    f"Please arrive 15 minutes early.\n\n"
                    f"Thank you,\nHospital Management System"
                )
                
                # Send via Google Chat Webhook
                success = send_google_chat_message(
                    patient.user.first_name,
                    message
                )
                
                # Alternatively, send via email
                if not success:
                    send_email_reminder(
                        patient.user.email,
                        "Appointment Reminder",
                        message
                    )
                
                reminders_sent += 1
            
            return {
                'status': 'success',
                'reminders_sent': reminders_sent,
                'message': f'Successfully sent {reminders_sent} reminders'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to send reminders: {str(e)}'
            }


def send_google_chat_message(recipient_name, message):
    """Send message via Google Chat Webhook"""
    webhook_url = os.getenv('GOOGLE_CHAT_WEBHOOK_URL')
    
    if not webhook_url:
        return False
    
    try:
        payload = {
            'text': f"**Reminder for {recipient_name}**\n\n{message}"
        }
        
        response = requests.post(webhook_url, json=payload, timeout=10)
        return response.status_code == 200
        
    except Exception as e:
        print(f"Failed to send Google Chat message: {str(e)}")
        return False


def send_email_reminder(recipient_email, subject, message):
    """Send email reminder"""
    try:
        msg = Message(
            subject=subject,
            recipients=[recipient_email],
            body=message
        )
        
        mail.send(msg)
        return True
        
    except Exception as e:
        print(f"Failed to send email: {str(e)}")
        return False
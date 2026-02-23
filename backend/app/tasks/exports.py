from celery import shared_task
from app.models.appointment import Appointment, AppointmentStatus
from app.models.patient import Patient
import csv
import os
from datetime import datetime

@shared_task
def export_treatment_history(patient_id):
    """
    User-triggered async task to export patient's treatment history as CSV
    """
    from app import create_app, db
    
    app = create_app()
    
    with app.app_context():
        try:
            patient = Patient.query.get(patient_id)
            if not patient:
                return {
                    'status': 'error',
                    'message': 'Patient not found'
                }
            
            # Get all completed appointments with treatments
            appointments = Appointment.query.filter_by(
                patient_id=patient_id,
                status=AppointmentStatus.COMPLETED
            ).order_by(Appointment.date.desc()).all()
            
            # Create exports directory if not exists
            exports_dir = os.path.join(app.config['UPLOAD_FOLDER'], '..', 'exports', 'csv')
            os.makedirs(exports_dir, exist_ok=True)
            
            # Generate filename
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"treatment_history_{patient_id}_{timestamp}.csv"
            filepath = os.path.join(exports_dir, filename)
            
            # Write CSV
            with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
                fieldnames = [
                    'User ID',
                    'Username',
                    'Patient Name',
                    'Consulting Doctor',
                    'Specialization',
                    'Appointment Date',
                    'Appointment Time',
                    'Diagnosis',
                    'Treatment/Prescription',
                    'Doctor Notes',
                    'Next Visit Date'
                ]
                
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for apt in appointments:
                    if apt.treatment:
                        writer.writerow({
                            'User ID': patient.user.id,
                            'Username': patient.user.username,
                            'Patient Name': f"{patient.user.first_name} {patient.user.last_name}",
                            'Consulting Doctor': f"Dr. {apt.doctor.user.first_name} {apt.doctor.user.last_name}",
                            'Specialization': apt.doctor.specialization,
                            'Appointment Date': apt.date.strftime('%Y-%m-%d'),
                            'Appointment Time': apt.time.strftime('%H:%M'),
                            'Diagnosis': apt.treatment.diagnosis,
                            'Treatment/Prescription': apt.treatment.prescription,
                            'Doctor Notes': apt.treatment.notes or 'N/A',
                            'Next Visit Date': apt.treatment.next_visit.strftime('%Y-%m-%d') if apt.treatment.next_visit else 'N/A'
                        })
            
            return {
                'status': 'success',
                'message': 'Export completed successfully',
                'file_path': filepath,
                'filename': filename,
                'records_count': len([a for a in appointments if a.treatment])
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Export failed: {str(e)}'
            }
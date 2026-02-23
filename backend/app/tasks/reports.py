from celery import shared_task
from app.models.appointment import Appointment, AppointmentStatus
from app.models.doctor import Doctor
from app.models.treatment import Treatment
from datetime import datetime, date, timedelta
from flask_mail import Message
from app import mail
import os

@shared_task
def generate_monthly_reports():
    """
    Scheduled task to generate and send monthly activity reports to doctors
    Runs on the first day of every month
    """
    from app import create_app, db
    
    app = create_app()
    
    with app.app_context():
        try:
            # Get last month's date range
            today = date.today()
            first_day_this_month = today.replace(day=1)
            last_day_last_month = first_day_this_month - timedelta(days=1)
            first_day_last_month = last_day_last_month.replace(day=1)
            
            # Get all active doctors
            doctors = Doctor.query.all()
            
            reports_sent = 0
            
            for doctor in doctors:
                # Generate report for this doctor
                report_html = generate_doctor_report(
                    doctor,
                    first_day_last_month,
                    last_day_last_month
                )
                
                # Send email with report
                send_monthly_report_email(
                    doctor.user.email,
                    doctor.user.first_name,
                    last_day_last_month.strftime('%B %Y'),
                    report_html
                )
                
                reports_sent += 1
            
            return {
                'status': 'success',
                'reports_sent': reports_sent,
                'message': f'Successfully sent {reports_sent} monthly reports'
            }
            
        except Exception as e:
            return {
                'status': 'error',
                'message': f'Failed to generate reports: {str(e)}'
            }


def generate_doctor_report(doctor, start_date, end_date):
    """Generate HTML report for doctor"""
    
    # Get appointments for the month
    appointments = Appointment.query.filter(
        Appointment.doctor_id == doctor.id,
        Appointment.date >= start_date,
        Appointment.date <= end_date
    ).all()
    
    # Calculate statistics
    total_appointments = len(appointments)
    completed_appointments = len([a for a in appointments if a.status == AppointmentStatus.COMPLETED])
    cancelled_appointments = len([a for a in appointments if a.status == AppointmentStatus.CANCELLED])
    
    # Get treatments
    treatments = []
    for apt in appointments:
        if apt.status == AppointmentStatus.COMPLETED and apt.treatment:
            treatments.append(apt.treatment)
    
    # Generate HTML report
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                font-family: Arial, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 800px;
                margin: 0 auto;
                padding: 20px;
            }}
            .header {{
                background-color: #0d6efd;
                color: white;
                padding: 20px;
                text-align: center;
                border-radius: 5px;
            }}
            .stats {{
                display: flex;
                justify-content: space-around;
                margin: 30px 0;
            }}
            .stat-card {{
                background-color: #f8f9fa;
                padding: 20px;
                border-radius: 5px;
                text-align: center;
                flex: 1;
                margin: 0 10px;
            }}
            .stat-number {{
                font-size: 2em;
                font-weight: bold;
                color: #0d6efd;
            }}
            .section {{
                margin: 30px 0;
            }}
            .section-title {{
                font-size: 1.5em;
                color: #0d6efd;
                border-bottom: 2px solid #0d6efd;
                padding-bottom: 10px;
                margin-bottom: 20px;
            }}
            .treatment-item {{
                background-color: #f8f9fa;
                padding: 15px;
                margin-bottom: 15px;
                border-radius: 5px;
                border-left: 4px solid #0d6efd;
            }}
            .footer {{
                text-align: center;
                margin-top: 40px;
                padding-top: 20px;
                border-top: 1px solid #ddd;
                color: #6c757d;
            }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>Monthly Activity Report</h1>
            <p>Dr. {doctor.user.first_name} {doctor.user.last_name}</p>
            <p>{start_date.strftime('%B %Y')}</p>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">{total_appointments}</div>
                <div>Total Appointments</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{completed_appointments}</div>
                <div>Completed</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">{cancelled_appointments}</div>
                <div>Cancelled</div>
            </div>
        </div>
        
        <div class="section">
            <div class="section-title">Treatments Provided</div>
    """
    
    if treatments:
        for treatment in treatments:
            html += f"""
            <div class="treatment-item">
                <strong>Date:</strong> {treatment.appointment.date.strftime('%B %d, %Y')}<br>
                <strong>Patient:</strong> {treatment.appointment.patient.user.first_name} {treatment.appointment.patient.user.last_name}<br>
                <strong>Diagnosis:</strong> {treatment.diagnosis}<br>
                <strong>Treatment:</strong> {treatment.prescription}
            </div>
            """
    else:
        html += "<p>No treatments recorded for this month.</p>"
    
    html += """
        </div>
        
        <div class="footer">
            <p>Hospital Management System</p>
            <p>This is an automated report generated on """ + datetime.now().strftime('%B %d, %Y') + """</p>
        </div>
    </body>
    </html>
    """
    
    return html


def send_monthly_report_email(recipient_email, doctor_name, month, report_html):
    """Send monthly report via email"""
    try:
        msg = Message(
            subject=f"Monthly Activity Report - {month}",
            recipients=[recipient_email],
            html=report_html
        )
        
        mail.send(msg)
        return True
        
    except Exception as e:
        print(f"Failed to send report email: {str(e)}")
        return False
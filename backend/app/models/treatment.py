from app import db
from datetime import datetime

class Treatment(db.Model):
    """Treatment/Medical Record model"""
    __tablename__ = 'treatments'
    
    id = db.Column(db.Integer, primary_key=True)
    appointment_id = db.Column(db.Integer, db.ForeignKey('appointments.id'), unique=True, nullable=False)
    
    # Treatment Details
    diagnosis = db.Column(db.Text, nullable=False)
    prescription = db.Column(db.Text, nullable=False)
    notes = db.Column(db.Text)
    
    # Follow-up
    next_visit = db.Column(db.Date)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self):
        return f'<Treatment {self.id} for Appointment {self.appointment_id}>'
    
    def to_dict(self):
        """Convert treatment to dictionary"""
        return {
            'id': self.id,
            'appointment_id': self.appointment_id,
            'diagnosis': self.diagnosis,
            'prescription': self.prescription,
            'notes': self.notes,
            'next_visit': self.next_visit.isoformat() if self.next_visit else None,
            'visit_date': self.appointment.date.isoformat(),
            'doctor_name': f"{self.appointment.doctor.user.first_name} {self.appointment.doctor.user.last_name}",
            'specialization': self.appointment.doctor.specialization
        }
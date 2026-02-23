from app import db
from datetime import datetime

class Appointment(db.Model):
    """Appointment model"""
    __tablename__ = 'appointments'
    
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('doctors.id'), nullable=False)
    
    # Appointment Details
    date = db.Column(db.Date, nullable=False, index=True)
    time = db.Column(db.Time, nullable=False)
    status = db.Column(db.String(20), default='booked')  # booked, completed, cancelled
    
    # Additional Information
    notes = db.Column(db.Text)  # Patient's reason for visit
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    treatment = db.relationship('Treatment', backref='appointment', uselist=False, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Appointment {self.id} - {self.status}>'
    
    def to_dict(self, include_details=False):
        """Convert appointment to dictionary"""
        data = {
            'id': self.id,
            'patient_id': self.patient_id,
            'doctor_id': self.doctor_id,
            'date': self.date.isoformat(),
            'time': self.time.strftime('%H:%M'),
            'status': self.status,
            'notes': self.notes,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
        
        if include_details:
            data.update({
                'patient_name': f"{self.patient.user.first_name} {self.patient.user.last_name}",
                'patient_phone': self.patient.user.phone,
                'doctor_name': f"{self.doctor.user.first_name} {self.doctor.user.last_name}",
                'specialization': self.doctor.specialization
            })
            
            if self.treatment:
                data['treatment'] = self.treatment.to_dict()
        
        return data


class AppointmentStatus:
    """Appointment status constants"""
    BOOKED = 'booked'
    COMPLETED = 'completed'
    CANCELLED = 'cancelled'
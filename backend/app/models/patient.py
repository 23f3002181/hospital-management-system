from app import db
from datetime import datetime

class Patient(db.Model):
    """Patient model"""
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    
    # Personal Information
    age = db.Column(db.Integer)
    gender = db.Column(db.String(10))
    address = db.Column(db.Text)
    blood_group = db.Column(db.String(5))
    
    # Medical Information
    medical_history = db.Column(db.Text)
    allergies = db.Column(db.Text)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    appointments = db.relationship('Appointment', backref='patient', lazy='dynamic')
    
    def __repr__(self):
        return f'<Patient {self.user.first_name} {self.user.last_name}>'
    
    def to_dict(self):
        """Convert patient to dictionary"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'firstName': self.user.first_name,
            'lastName': self.user.last_name,
            'username': self.user.username,
            'email': self.user.email,
            'phone': self.user.phone,
            'age': self.age,
            'gender': self.gender,
            'address': self.address,
            'blood_group': self.blood_group,
            'medical_history': self.medical_history,
            'allergies': self.allergies,
            'isActive': self.user.is_active,
            'registrationDate': self.user.created_at.isoformat() if self.user.created_at else None
        }
from functools import wraps
from flask import jsonify
from flask_jwt_extended import verify_jwt_in_request, get_jwt_identity
from app.models.user import User

def role_required(*roles):
    """Decorator to require specific role(s)"""
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            current_user_id = get_jwt_identity()
            user = User.query.get(current_user_id)
            
            if not user:
                return jsonify({'message': 'User not found'}), 404
            
            if not user.is_active:
                return jsonify({'message': 'Account is inactive'}), 403
            
            if user.role not in roles:
                return jsonify({'message': 'Access denied. Insufficient permissions'}), 403
            
            return fn(*args, **kwargs)
        return wrapper
    return decorator

def admin_required(fn):
    """Decorator to require admin role"""
    return role_required('admin')(fn)

def doctor_required(fn):
    """Decorator to require doctor role"""
    return role_required('doctor')(fn)

def patient_required(fn):
    """Decorator to require patient role"""
    return role_required('patient')(fn)
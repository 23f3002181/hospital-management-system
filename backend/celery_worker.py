from app import create_app
from celery import Celery
import os

def make_celery(app):
    """Create Celery instance"""
    celery = Celery(
        app.import_name,
        broker=app.config['CELERY_BROKER_URL'],
        backend=app.config['CELERY_RESULT_BACKEND']
    )
    celery.conf.update(app.config)
    
    class ContextTask(celery.Task):
        def __call__(self, *args, **kwargs):
            with app.app_context():
                return self.run(*args, **kwargs)
    
    celery.Task = ContextTask
    return celery

# Create Flask app and Celery instance
flask_app = create_app(os.getenv('FLASK_ENV') or 'development')
celery = make_celery(flask_app)

if __name__ == '__main__':
    celery.start()
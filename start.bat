@echo off
echo Starting Hospital Management System...

echo Starting Redis...
start redis-server

echo Starting Flask Backend...
cd backend
call venv\Scripts\activate
start python run.py

echo Starting Celery Worker...
start celery -A celery_worker.celery worker --pool=solo --loglevel=info

echo Starting Celery Beat...
start celery -A celery_worker.celery beat --loglevel=info

cd ..

echo Starting Vue.js Frontend...
cd frontend
start npm run serve

cd ..

echo.
echo =========================================
echo Hospital Management System is running!
echo =========================================
echo Frontend: http://localhost:8080
echo Backend:  http://localhost:5000
echo.
echo Press any key to continue...
pause
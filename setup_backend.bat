@echo off
echo ====================================
echo RS Shoes Backend Setup
echo ====================================
echo.

echo [1/4] Installing Python dependencies...
pip install -r requirements.txt
echo.

echo [2/4] Creating database migrations...
python manage.py makemigrations
echo.

echo [3/4] Applying migrations...
python manage.py migrate
echo.

echo [4/4] Creating superuser...
echo Please enter admin credentials:
python manage.py createsuperuser
echo.

echo ====================================
echo Setup Complete!
echo ====================================
echo.
echo To start the server, run:
echo   python manage.py runserver
echo.
echo Then access admin panel at:
echo   http://127.0.0.1:8000/admin/
echo.
pause

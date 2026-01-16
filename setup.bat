@echo off
echo ================================
echo Django E-Commerce Setup Script
echo ================================
echo.

echo Step 1: Creating virtual environment...
python -m venv venv
if %errorlevel% neq 0 (
    echo Error creating virtual environment!
    pause
    exit /b %errorlevel%
)

echo Step 2: Activating virtual environment...
call venv\Scripts\activate.bat

echo Step 3: Installing dependencies...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo Error installing dependencies!
    pause
    exit /b %errorlevel%
)

echo Step 4: Running migrations...
python manage.py makemigrations
python manage.py migrate
if %errorlevel% neq 0 (
    echo Error running migrations!
    pause
    exit /b %errorlevel%
)

echo Step 5: Collecting static files...
python manage.py collectstatic --noinput
if %errorlevel% neq 0 (
    echo Warning: Error collecting static files. Continuing...
)

echo.
echo ================================
echo Setup Complete!
echo ================================
echo.
echo To create an admin user, run:
echo   python manage.py createsuperuser
echo.
echo To start the development server, run:
echo   python manage.py runserver
echo.
echo Then open your browser to:
echo   http://127.0.0.1:8000/
echo.
pause

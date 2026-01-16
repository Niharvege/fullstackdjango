@echo off
echo ================================
echo AWS Elastic Beanstalk Deployment
echo ================================
echo.

REM Check if EB CLI is installed
where eb >nul 2>nul
if %errorlevel% neq 0 (
    echo EB CLI not found. Installing...
    pip install awsebcli
)

echo.
echo Step 1: Initialize Elastic Beanstalk
echo ====================================
echo.
echo You will be prompted to:
echo 1. Select your AWS region
echo 2. Enter application name (e.g., ecommerce-django)
echo 3. Select Python platform
echo 4. Setup SSH for EC2 access
echo.
pause

eb init -p python-3.11

echo.
echo Step 2: Create Environment
echo ====================================
echo.
echo Creating production environment...
echo This will take 5-10 minutes...
echo.
pause

eb create ecommerce-env

echo.
echo Step 3: Set Environment Variables
echo ====================================
echo.
echo Generating secure secret key...

REM Generate secret key using Python
for /f "delims=" %%i in ('python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"') do set SECRET_KEY=%%i

eb setenv DJANGO_SECRET_KEY="%SECRET_KEY%" DEBUG=False ALLOWED_HOSTS=".elasticbeanstalk.com,.amazonaws.com"

echo.
echo ================================
echo Deployment Complete!
echo ================================
echo.
echo Your application is now deployed!
echo.
echo Next steps:
echo 1. Create admin user: eb ssh, then run manage.py createsuperuser
echo 2. Open your app: eb open
echo.
echo Useful commands:
echo - eb status  : Check application status
echo - eb logs    : View application logs
echo - eb deploy  : Deploy updates
echo - eb open    : Open in browser
echo.
pause

eb open

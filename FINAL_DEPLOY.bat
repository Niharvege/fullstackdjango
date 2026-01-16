@echo off
echo ========================================
echo FINAL DEPLOYMENT TO AWS
echo ========================================
echo.
echo This will:
echo - Create EC2 instances
echo - Set up load balancer
echo - Configure auto-scaling
echo - Deploy your Django app
echo - Load sample products
echo.
echo Estimated time: 5-10 minutes
echo.
pause

echo.
echo Starting deployment...
echo.

cd C:\Users\16093\Desktop\FullstackDjango
C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/eb.exe create ecommerce-env

if %errorlevel% equ 0 (
    echo.
    echo ========================================
    echo DEPLOYMENT SUCCESSFUL!
    echo ========================================
    echo.
    
    echo Generating secure secret key...
    for /f "delims=" %%i in ('C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/python.exe -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"') do set SECRET_KEY=%%i
    
    echo.
    echo Setting environment variables...
    C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/eb.exe setenv DJANGO_SECRET_KEY="%SECRET_KEY%" DEBUG=False
    
    echo.
    echo ========================================
    echo NEXT STEPS:
    echo ========================================
    echo.
    echo 1. Create admin user:
    echo    eb ssh
    echo    cd /var/app/current
    echo    source /var/app/venv/*/bin/activate
    echo    python manage.py createsuperuser
    echo    exit
    echo.
    echo 2. Open your application:
    echo    eb open
    echo.
    echo Your app is LIVE!
    echo.
    
    echo Opening application in browser...
    timeout /t 3 >nul
    C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/eb.exe open
) else (
    echo.
    echo ========================================
    echo DEPLOYMENT FAILED
    echo ========================================
    echo.
    echo Check logs with: eb logs --all
    echo.
)

pause

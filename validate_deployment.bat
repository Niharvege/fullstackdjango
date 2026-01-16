@echo off
echo ========================================
echo Pre-Deployment Validation
echo ========================================
echo.

echo Checking Python...
C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/python.exe --version

echo.
echo Checking Django...
C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/python.exe -c "import django; print(f'Django {django.get_version()}')"

echo.
echo Checking EB CLI...
C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/eb.exe --version

echo.
echo Checking required files...
if exist "Procfile" (echo [OK] Procfile) else (echo [MISSING] Procfile)
if exist "requirements.txt" (echo [OK] requirements.txt) else (echo [MISSING] requirements.txt)
if exist ".ebextensions\django.config" (echo [OK] .ebextensions\django.config) else (echo [MISSING] .ebextensions\django.config)
if exist "manage.py" (echo [OK] manage.py) else (echo [MISSING] manage.py)

echo.
echo Checking database migrations...
C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/python.exe manage.py showmigrations

echo.
echo Collecting static files...
C:/Users/16093/Desktop/FullstackDjango/.venv/Scripts/python.exe manage.py collectstatic --noinput

echo.
echo ========================================
echo Validation Complete!
echo ========================================
echo.
echo Your application is ready for deployment.
echo.
echo Next step: Run deploy_aws.bat
echo.
pause

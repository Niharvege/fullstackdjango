@echo off
echo ================================
echo Deploying Updates to AWS EB
echo ================================
echo.

echo Collecting static files...
.venv\Scripts\python.exe manage.py collectstatic --noinput

echo.
echo Deploying to Elastic Beanstalk...
eb deploy

echo.
echo Deployment complete!
echo Opening application...
eb open

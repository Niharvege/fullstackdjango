## AWS Elastic Beanstalk Deployment - Quick Start

### Your application is now ready for AWS Elastic Beanstalk!

## 🚀 Quick Deploy (3 Commands)

```bash
# 1. Install EB CLI
pip install awsebcli

# 2. Run automated deployment script
deploy_aws.bat

# 3. That's it! Your app is live!
```

## 📋 Manual Deployment Steps

### Step 1: Install EB CLI
```bash
pip install awsebcli
```

### Step 2: Configure AWS
```bash
aws configure
```
Enter your AWS credentials (get from AWS IAM Console)

### Step 3: Initialize EB Application
```bash
cd C:\Users\16093\Desktop\FullstackDjango
eb init -p python-3.11 ecommerce-django
```

### Step 4: Create Environment & Deploy
```bash
eb create ecommerce-env
```
**Wait 5-10 minutes for deployment**

### Step 5: Set Environment Variables
```bash
# Generate secret key
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# Set variables
eb setenv DJANGO_SECRET_KEY="generated-key-from-above" DEBUG=False
```

### Step 6: Open Your App
```bash
eb open
```

## ✅ What's Configured

- ✅ Production-ready settings.py
- ✅ Environment variable support
- ✅ PostgreSQL database support (optional)
- ✅ Static files configuration
- ✅ Gunicorn WSGI server
- ✅ Nginx configuration
- ✅ Auto-scaling enabled
- ✅ HTTPS redirect support
- ✅ Migration automation
- ✅ Sample data loading

## 📦 Files Added for Deployment

- `Procfile` - Process configuration
- `.ebextensions/` - EB configuration files
- `.platform/` - Nginx configuration
- `.ebignore` - Files to exclude from deployment
- `AWS_DEPLOYMENT_GUIDE.md` - Detailed deployment guide
- `deploy_aws.bat` - Automated deployment script
- `update_deployment.bat` - Update existing deployment
- `.env.example` - Environment variables template

## 🎯 Useful Commands

```bash
eb status              # Check application status
eb logs                # View application logs
eb deploy              # Deploy updates
eb open                # Open app in browser
eb ssh                 # SSH into EC2 instance
eb health              # Check environment health
eb config              # Edit configuration
eb terminate           # Delete environment
```

## 🔐 Create Admin User

After deployment:
```bash
eb ssh
cd /var/app/current
source /var/app/venv/*/bin/activate
python manage.py createsuperuser
exit
```

## 💰 Cost Estimate

- Free Tier (first 12 months): $0
- After Free Tier: ~$15-30/month
- With RDS Database: ~$30-50/month

## 📚 Documentation

See `AWS_DEPLOYMENT_GUIDE.md` for complete documentation.

## ⚠️ Before Production

1. Change `SECRET_KEY` to secure random value
2. Set `DEBUG=False`
3. Update `ALLOWED_HOSTS` with your domain
4. Consider using RDS for database
5. Configure S3 for media files
6. Set up HTTPS with SSL certificate

## 🆘 Troubleshooting

**Problem: Deployment fails**
```bash
eb logs --all
```

**Problem: 502 Bad Gateway**
- Check logs: `eb logs`
- Verify requirements.txt is correct
- Check database migrations

**Problem: Static files not loading**
```bash
eb ssh
cd /var/app/current
source /var/app/venv/*/bin/activate
python manage.py collectstatic
```

## 🎉 You're Ready!

Run `deploy_aws.bat` to start deployment!

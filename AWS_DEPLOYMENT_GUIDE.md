# AWS Elastic Beanstalk Deployment Guide

## Prerequisites

1. **AWS Account** - You need an active AWS account
2. **AWS CLI** - Install from https://aws.amazon.com/cli/
3. **EB CLI** - Install using pip

## Step 1: Install EB CLI

```bash
pip install awsebcli
```

## Step 2: Configure AWS Credentials

```bash
aws configure
```

Enter your:
- AWS Access Key ID
- AWS Secret Access Key
- Default region (e.g., us-east-1)
- Default output format (json)

## Step 3: Initialize Elastic Beanstalk

From the project directory:

```bash
cd C:\Users\16093\Desktop\FullstackDjango
eb init
```

**Follow the prompts:**
1. Select your AWS region
2. Create a new application: `ecommerce-django`
3. Select platform: `Python 3.11`
4. Choose platform branch: `Python 3.11 running on 64bit Amazon Linux 2023`
5. Setup SSH: `yes` (recommended)
6. Create keypair for SSH

## Step 4: Create Environment

```bash
eb create ecommerce-env
```

**Configuration options:**
- Environment name: `ecommerce-env` (or your choice)
- DNS CNAME prefix: Will auto-generate (or specify)
- Load balancer: Classic (or Application)

This will:
- Create EC2 instances
- Set up load balancer
- Configure auto-scaling
- Deploy your application

**Wait 5-10 minutes for deployment to complete**

## Step 5: Set Environment Variables

```bash
eb setenv DJANGO_SECRET_KEY="your-super-secret-key-here-change-this" DEBUG=False ALLOWED_HOSTS=".elasticbeanstalk.com,.amazonaws.com"
```

**Generate a secure secret key:**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

## Step 6: Create Admin User

After deployment, SSH into your instance:

```bash
eb ssh
```

Then run:
```bash
cd /var/app/current
source /var/app/venv/*/bin/activate
python manage.py createsuperuser
exit
```

## Step 7: Open Your Application

```bash
eb open
```

This will open your deployed application in your browser!

## Useful EB Commands

### View Application Status
```bash
eb status
```

### View Logs
```bash
eb logs
```

### Deploy Updates
After making changes:
```bash
eb deploy
```

### View Environment Health
```bash
eb health
```

### Terminate Environment (Cleanup)
```bash
eb terminate ecommerce-env
```

## Environment URLs

Your app will be available at:
- `http://ecommerce-env.eba-xxxxxxxx.region.elasticbeanstalk.com`

## Optional: Add Database (RDS)

### Create RDS PostgreSQL database:

```bash
eb create ecommerce-env --database.engine postgres --database.username admin
```

Or add later via AWS Console:
1. Go to Elastic Beanstalk Console
2. Select your environment
3. Configuration → Database → Modify
4. Choose PostgreSQL
5. Set username and password

## Optional: Configure HTTPS

1. Get SSL certificate from AWS Certificate Manager
2. In EB Console: Configuration → Load Balancer
3. Add listener on port 443
4. Select your SSL certificate

## Production Checklist

Before going to production:

- [ ] Set `DEBUG=False`
- [ ] Change `SECRET_KEY` to a secure random value
- [ ] Update `ALLOWED_HOSTS` with your domain
- [ ] Set up RDS database (PostgreSQL)
- [ ] Configure S3 for media files (product images)
- [ ] Set up HTTPS with SSL certificate
- [ ] Configure custom domain name
- [ ] Set up CloudWatch monitoring
- [ ] Enable backups
- [ ] Review security settings

## Troubleshooting

### View detailed logs:
```bash
eb logs --all
```

### SSH into instance:
```bash
eb ssh
```

### Check deployed files:
```bash
eb ssh
cd /var/app/current
ls -la
```

### Force redeploy:
```bash
eb deploy --staged
```

## Cost Estimate

- **t2.micro** (Free Tier eligible): $0/month for first 12 months
- **t3.small**: ~$15-20/month
- **RDS db.t3.micro**: ~$15/month
- **Load Balancer**: ~$15/month

**Total**: $0-50/month depending on configuration and traffic

## Scaling Configuration

Auto-scaling is enabled by default:
- Minimum instances: 1
- Maximum instances: 4
- Trigger: CPU > 80%

Configure in EB Console: Configuration → Capacity

## Support

- AWS Documentation: https://docs.aws.amazon.com/elasticbeanstalk/
- EB CLI Docs: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/eb-cli3.html
- Django on EB: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/create-deploy-python-django.html

---

## Quick Deployment Script

Save this as `deploy.bat`:

```batch
@echo off
echo Deploying to AWS Elastic Beanstalk...
eb deploy
echo.
echo Deployment complete!
eb open
```

Run: `deploy.bat`

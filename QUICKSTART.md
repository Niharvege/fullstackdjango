# Quick Start Guide - Django E-Commerce Website

## 🚀 Getting Started in 5 Minutes

### Option 1: Automated Setup (Recommended)

1. **Run the setup script**:
   ```bash
   setup.bat
   ```
   This will automatically:
   - Create a virtual environment
   - Install all dependencies
   - Run database migrations
   - Collect static files

2. **Create an admin user**:
   ```bash
   venv\Scripts\activate
   python manage.py createsuperuser
   ```
   Follow the prompts to create your admin account.

3. **Load sample products** (optional):
   ```bash
   python manage.py load_sample_data
   ```

4. **Start the server**:
   ```bash
   run.bat
   ```
   Or manually:
   ```bash
   python manage.py runserver
   ```

5. **Open your browser**:
   - Home page: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

### Option 2: Manual Setup

If you prefer to set up manually:

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Mac/Linux

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Load sample data (optional)
python manage.py load_sample_data

# Collect static files
python manage.py collectstatic --noinput

# Run server
python manage.py runserver
```

## 📦 What's Included

- ✅ Complete Django backend
- ✅ Product catalog with images
- ✅ Shopping cart functionality
- ✅ Checkout process
- ✅ Order management
- ✅ Admin panel
- ✅ Responsive design
- ✅ Modern CSS styling
- ✅ JavaScript interactivity
- ✅ AWS Elastic Beanstalk ready

## 🛍️ Using the Application

### As a Customer:

1. **Browse Products**: View all products on the home page
2. **Product Details**: Click any product to see more details
3. **Add to Cart**: Click "Add to Cart" to add items
4. **View Cart**: Click the cart icon to review your items
5. **Checkout**: Click "Proceed to Checkout" and fill in your details
6. **Confirmation**: View your order confirmation

### As an Admin:

1. **Login**: Go to http://127.0.0.1:8000/admin/
2. **Add Products**: Click "Products" → "Add Product"
3. **Manage Orders**: View and update order status
4. **View Customers**: Check user information

## 📝 Adding Your First Product

1. Go to the admin panel: http://127.0.0.1:8000/admin/
2. Log in with your superuser credentials
3. Click on "Products" under the SHOP section
4. Click "ADD PRODUCT" button
5. Fill in the details:
   - **Name**: Product name (e.g., "Laptop")
   - **Description**: Product description
   - **Price**: Product price (e.g., 999.99)
   - **Stock**: Available quantity (e.g., 10)
   - **Image**: Upload a product image (optional)
   - **Is active**: Check this box to make the product visible
6. Click "SAVE"

The product will now appear on your home page!

## 🎨 Customization

### Change Site Name:
Edit [shop/templates/shop/base.html](shop/templates/shop/base.html#L15) and change "ShopNow" to your brand name.

### Change Colors:
Edit [static/css/styles.css](static/css/styles.css) and update the color variables.

### Add More Features:
- User authentication: Enable Django's built-in auth views
- Payment processing: Integrate Stripe or PayPal
- Email notifications: Configure Django's email backend

## 🚢 Deployment to AWS Elastic Beanstalk

1. **Install EB CLI**:
   ```bash
   pip install awsebcli
   ```

2. **Initialize EB**:
   ```bash
   eb init -p python-3.11 ecommerce-app
   ```

3. **Create environment**:
   ```bash
   eb create ecommerce-env
   ```

4. **Deploy**:
   ```bash
   eb deploy
   ```

5. **Open app**:
   ```bash
   eb open
   ```

## ⚙️ Environment Variables (Production)

Before deploying to production, set these environment variables:

```bash
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=your-domain.com,www.your-domain.com
DATABASE_URL=your-database-url  # If using PostgreSQL
```

## 🧪 Running Tests

```bash
python manage.py test shop
```

## 📚 Key Files

- `manage.py` - Django management script
- `ecommerce_project/settings.py` - Project configuration
- `shop/models.py` - Database models
- `shop/views.py` - View logic
- `shop/urls.py` - URL routing
- `shop/templates/` - HTML templates
- `static/` - CSS, JavaScript, and images
- `requirements.txt` - Python dependencies

## 🆘 Troubleshooting

### Issue: "No module named django"
**Solution**: Make sure your virtual environment is activated and dependencies are installed.

### Issue: Static files not loading
**Solution**: Run `python manage.py collectstatic --noinput`

### Issue: Database errors
**Solution**: Run `python manage.py migrate`

### Issue: Images not showing
**Solution**: Make sure `MEDIA_ROOT` is configured and the development server is running.

## 📞 Need Help?

- Check the [README.md](README.md) for detailed documentation
- Review Django documentation: https://docs.djangoproject.com/
- Check the code comments in each file

## 🎉 You're All Set!

Your Django e-commerce website is now ready to use. Happy coding! 🚀

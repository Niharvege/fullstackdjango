# Django E-Commerce Website

A complete, fully functional e-commerce website built with Django. This application is ready for deployment on AWS Elastic Beanstalk.

## Features

- **Product Management**: Browse products with images, descriptions, and prices
- **Shopping Cart**: Add/remove products, update quantities
- **Checkout**: Simple form-based checkout process
- **Order Management**: Track orders with order confirmation
- **Admin Panel**: Full Django admin interface for managing products, orders, and users
- **Responsive Design**: Modern, clean UI that works on all devices

## Project Structure

```
FullstackDjango/
├── ecommerce_project/       # Main project directory
│   ├── settings.py          # Project settings
│   ├── urls.py              # Main URL configuration
│   ├── wsgi.py              # WSGI configuration for deployment
│   └── asgi.py              # ASGI configuration
├── shop/                    # Main app
│   ├── models.py            # Database models (Product, Cart, Order)
│   ├── views.py             # View functions
│   ├── urls.py              # App URL configuration
│   ├── admin.py             # Admin panel configuration
│   └── templates/           # HTML templates
│       └── shop/
│           ├── base.html
│           ├── index.html
│           ├── product_detail.html
│           ├── cart.html
│           ├── checkout.html
│           └── order_confirmation.html
├── static/                  # Static files
│   ├── css/
│   │   └── styles.css       # Main stylesheet
│   ├── js/
│   │   └── main.js          # JavaScript functionality
│   └── images/
│       └── placeholder.jpg  # Default product image
├── manage.py                # Django management script
└── requirements.txt         # Python dependencies
```

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Local Development

1. **Clone or navigate to the project directory**:
   ```bash
   cd c:\Users\16093\Desktop\FullstackDjango
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   # source venv/bin/activate  # On macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Create a superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. **Collect static files**:
   ```bash
   python manage.py collectstatic --noinput
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

8. **Access the application**:
   - Home page: http://127.0.0.1:8000/
   - Admin panel: http://127.0.0.1:8000/admin/

### Adding Sample Products

1. Log in to the admin panel at http://127.0.0.1:8000/admin/
2. Click on "Products" and then "Add Product"
3. Fill in the product details (name, description, price, stock)
4. Optionally upload a product image
5. Save the product

## AWS Elastic Beanstalk Deployment

This application is configured for deployment on AWS Elastic Beanstalk.

### Deployment Steps

1. **Install the EB CLI**:
   ```bash
   pip install awsebcli
   ```

2. **Initialize Elastic Beanstalk**:
   ```bash
   eb init -p python-3.11 ecommerce-app
   ```

3. **Create an environment and deploy**:
   ```bash
   eb create ecommerce-env
   ```

4. **Set environment variables** (optional):
   ```bash
   eb setenv DJANGO_SECRET_KEY='your-secret-key-here'
   eb setenv DEBUG=False
   ```

5. **Deploy updates**:
   ```bash
   eb deploy
   ```

6. **Open the application**:
   ```bash
   eb open
   ```

### Important Configuration for Production

Before deploying to production, update the following in `settings.py`:

1. Change `SECRET_KEY` to a secure random value
2. Set `DEBUG = False`
3. Update `ALLOWED_HOSTS` with your domain
4. Configure a production database (e.g., PostgreSQL or MySQL)

## Models

### Product
- Name, description, price
- Image upload
- Stock tracking
- Active/inactive status

### Cart
- User or session-based
- Calculated total price
- Item count tracking

### CartItem
- Links cart to products
- Quantity management
- Subtotal calculation

### Order
- Customer information
- Shipping address
- Order status tracking
- Total amount

### OrderItem
- Individual items in an order
- Preserves product details at time of purchase

## Features in Detail

### Shopping Experience
- Browse all products on the home page
- View detailed product information
- Add products to cart with quantity selection
- Modify cart (increase/decrease quantity, remove items)
- Simple checkout process with form validation
- Order confirmation page

### Admin Features
- Manage products (add, edit, delete)
- View and update order status
- Track inventory
- User management

### UI/UX
- Responsive design for mobile and desktop
- Modern, clean interface
- Smooth animations and transitions
- Form validation with user feedback
- Alert messages for user actions
- Shopping cart badge showing item count

## Technologies Used

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3, JavaScript (ES6)
- **Image Processing**: Pillow
- **Database**: SQLite (development) - easily configurable for PostgreSQL/MySQL in production
- **Deployment**: AWS Elastic Beanstalk ready

## Security Considerations

- CSRF protection enabled
- Session-based cart for anonymous users
- User authentication for order history
- Input validation on all forms
- Secure password hashing

## Future Enhancements

Potential features to add:
- User registration and login
- Product search and filtering
- Product categories
- Payment gateway integration
- Email notifications
- Order tracking
- Product reviews and ratings
- Wishlist functionality

## Support

For issues or questions, please check the Django documentation at https://docs.djangoproject.com/

## License

This project is open source and available for educational purposes.

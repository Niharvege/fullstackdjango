# Project Structure

```
FullstackDjango/
│
├── 📁 ecommerce_project/           # Main Django project directory
│   ├── __init__.py                 # Python package marker
│   ├── settings.py                 # Project settings & configuration
│   ├── urls.py                     # Main URL routing
│   ├── wsgi.py                     # WSGI application (for deployment)
│   └── asgi.py                     # ASGI application (for async)
│
├── 📁 shop/                        # Main application
│   ├── __init__.py                 # Python package marker
│   ├── models.py                   # Database models (Product, Cart, Order)
│   ├── views.py                    # View functions (business logic)
│   ├── urls.py                     # App-specific URL routing
│   ├── admin.py                    # Django admin configuration
│   ├── apps.py                     # App configuration
│   ├── tests.py                    # Unit tests
│   │
│   ├── 📁 templates/shop/          # HTML templates
│   │   ├── base.html               # Base template (layout, nav, footer)
│   │   ├── index.html              # Home page (product list)
│   │   ├── product_detail.html     # Product detail page
│   │   ├── cart.html               # Shopping cart page
│   │   ├── checkout.html           # Checkout form page
│   │   └── order_confirmation.html # Order confirmation page
│   │
│   └── 📁 management/              # Custom management commands
│       ├── __init__.py
│       └── 📁 commands/
│           ├── __init__.py
│           └── load_sample_data.py # Command to load sample products
│
├── 📁 static/                      # Static files (CSS, JS, images)
│   ├── 📁 css/
│   │   └── styles.css              # Main stylesheet
│   ├── 📁 js/
│   │   └── main.js                 # JavaScript functionality
│   └── 📁 images/
│       └── placeholder.jpg         # Default product image
│
├── 📁 .ebextensions/               # AWS Elastic Beanstalk configuration
│   └── django.config               # EB deployment settings
│
├── 📄 manage.py                    # Django management script
├── 📄 requirements.txt             # Python dependencies
├── 📄 .gitignore                   # Git ignore rules
├── 📄 README.md                    # Comprehensive documentation
├── 📄 QUICKSTART.md                # Quick start guide
├── 📄 setup.bat                    # Automated setup script (Windows)
└── 📄 run.bat                      # Server start script (Windows)

# Generated files (after running migrations):
├── 📁 staticfiles/                 # Collected static files (for deployment)
├── 📁 media/                       # User-uploaded files (product images)
├── 📁 venv/                        # Virtual environment (not in git)
└── 📄 db.sqlite3                   # SQLite database (development)
```

## File Descriptions

### Core Django Files

- **manage.py**: Command-line utility for Django tasks (migrations, server, etc.)
- **settings.py**: All project settings (database, apps, static files, etc.)
- **urls.py**: URL routing configuration
- **wsgi.py**: WSGI interface for production deployment

### Application Files

- **models.py**: Database schema (Product, Cart, CartItem, Order, OrderItem)
- **views.py**: Request handlers and business logic
- **admin.py**: Admin panel customization
- **urls.py**: URL patterns for the shop app

### Templates

All templates use Django template language with:
- `{% %}` for logic (loops, conditionals, includes)
- `{{ }}` for variables
- Template inheritance via `{% extends %}`

### Static Files

- **styles.css**: Complete responsive styling
- **main.js**: Form validation, animations, interactivity
- **placeholder.jpg**: Default image for products without images

### Deployment Files

- **requirements.txt**: Lists all Python packages needed
- **.ebextensions/**: AWS Elastic Beanstalk configuration
- **.gitignore**: Files to exclude from version control

### Helper Scripts

- **setup.bat**: Automated first-time setup
- **run.bat**: Quick server start
- **load_sample_data.py**: Populate database with sample products

## Database Schema

```
┌─────────────┐
│   Product   │
├─────────────┤
│ id          │
│ name        │
│ description │
│ price       │
│ image       │
│ stock       │
│ is_active   │
│ created_at  │
│ updated_at  │
└─────────────┘
       │
       │ (Many-to-One)
       │
       ▼
┌─────────────┐
│  CartItem   │
├─────────────┤
│ id          │
│ cart_id     │◄─────┐
│ product_id  │      │
│ quantity    │      │ (Many-to-One)
│ added_at    │      │
└─────────────┘      │
                     │
                ┌────┴─────┐
                │   Cart   │
                ├──────────┤
                │ id       │
                │ user_id  │
                │ session  │
                │ created  │
                └──────────┘

┌──────────────┐
│    Order     │
├──────────────┤
│ id           │
│ user_id      │
│ first_name   │
│ last_name    │
│ email        │
│ phone        │
│ address      │
│ city         │
│ state        │
│ zip_code     │
│ total_amount │
│ status       │
│ created_at   │
└──────────────┘
       │
       │ (One-to-Many)
       │
       ▼
┌──────────────┐
│  OrderItem   │
├──────────────┤
│ id           │
│ order_id     │
│ product_id   │
│ product_name │
│ product_price│
│ quantity     │
└──────────────┘
```

## URL Structure

```
/ (home)                           → index.html
/product/<id>/                     → product_detail.html
/cart/                             → cart.html
/add-to-cart/<id>/                 → (POST) redirect to cart
/update-cart/<item_id>/            → (POST) redirect to cart
/remove-from-cart/<item_id>/       → (POST) redirect to cart
/checkout/                         → checkout.html
/order-confirmation/<order_id>/    → order_confirmation.html
/admin/                            → Django admin panel
```

## Key Features by File

### models.py
- Product management with stock tracking
- Session-based and user-based carts
- Order processing with status tracking

### views.py
- Product listing and details
- Cart management (add, update, remove)
- Checkout and order creation
- Session handling for anonymous users

### templates/
- Responsive design
- Dynamic content rendering
- Form validation
- Shopping cart badge
- Alert messages

### static/css/styles.css
- Modern, clean design
- Grid layouts
- Hover effects
- Mobile responsive
- Custom animations

### static/js/main.js
- Form validation
- Auto-hide messages
- Quantity validation
- Scroll animations
- Interactive cart

## Technologies

- **Backend**: Django 4.2
- **Frontend**: HTML5, CSS3 (Grid/Flexbox), Vanilla JavaScript
- **Database**: SQLite (dev), PostgreSQL ready (prod)
- **Image Handling**: Pillow
- **Deployment**: AWS Elastic Beanstalk compatible

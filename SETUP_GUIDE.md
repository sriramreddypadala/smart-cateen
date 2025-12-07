# Smart Canteen Management System - Complete Setup Guide

## Quick Start (5 Minutes)

### Step 1: Install Django
```bash
pip install -r requirements.txt
```

### Step 2: Run Migrations
```bash
python manage.py migrate
```

### Step 3: Create Admin User
```bash
python manage.py createsuperuser
```

Example:
- Username: `admin`
- Email: `admin@canteen.com`
- Password: `admin123` (change in production)

### Step 4: Seed Sample Data (Optional)
```bash
python manage.py seed_data
```

This creates 10 menu items and 2 combo offers.

### Step 5: Start Server
```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000/

---

## Detailed Setup Instructions

### Prerequisites
- Python 3.8 or higher
- pip (comes with Python)
- Git (optional)

### Installation Steps

#### 1. Create Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

#### 3. Database Setup

**Run migrations:**
```bash
python manage.py migrate
```

This creates the SQLite database with all tables.

#### 4. Create Admin Account

```bash
python manage.py createsuperuser
```

Follow the prompts:
- Username: Enter a username (e.g., `admin`)
- Email: Enter admin email
- Password: Enter a strong password
- Confirm Password: Re-enter password

**Important**: This user will have admin privileges. Keep credentials safe.

#### 5. (Optional) Load Sample Data

```bash
python manage.py seed_data
```

This command creates:
- 10 menu items (Biryani, Fried Rice, Burger, Pizza, etc.)
- 2 combo offers
- Sample stock quantities

#### 6. Start Development Server

```bash
python manage.py runserver
```

Output:
```
Starting development server at http://127.0.0.1:8000/
Quit the server with CONTROL-C.
```

---

## Accessing the Application

### Home Page
- URL: http://127.0.0.1:8000/
- Features: Featured items, special offers, how-it-works section

### Student Features

#### Registration
- URL: http://127.0.0.1:8000/register/
- Required fields: First Name, Last Name, Email, Phone Number, Password
- After registration, you'll be redirected to login

#### Login
- URL: http://127.0.0.1:8000/login/
- Use email and password from registration

#### Menu
- URL: http://127.0.0.1:8000/menu/
- Features:
  - Search by item name
  - Filter by Veg/Non-Veg
  - Sort by price (low-to-high, high-to-low)
  - Filter fast preparation items
  - Add items to cart

#### Shopping Cart
- URL: http://127.0.0.1:8000/cart/
- Features:
  - View all items in cart
  - Adjust quantities
  - Remove items
  - See order summary
  - Proceed to checkout

#### Checkout
- URL: http://127.0.0.1:8000/checkout/
- Features:
  - Review order items
  - Select pickup time (12:00 PM - 3:00 PM)
  - Add special instructions
  - Confirm order

#### Order History
- URL: http://127.0.0.1:8000/orders/
- Features:
  - View all past and upcoming orders
  - See order status
  - View order details

#### Notifications
- URL: http://127.0.0.1:8000/notifications/
- Features:
  - View all notifications
  - Mark notifications as read
  - See notification types (Stock, Offer, Order Update)

### Admin Features

#### Admin Dashboard
- URL: http://127.0.0.1:8000/admin-dashboard/
- Shows:
  - Total orders count
  - Pending orders
  - Ready for pickup orders
  - Total menu items
  - Low stock alerts

#### Manage Menu Items
- URL: http://127.0.0.1:8000/admin-dashboard/items/
- Features:
  - Add new items
  - Edit existing items
  - Delete items
  - Update stock quantities
  - Mark items in/out of stock

**To Add an Item:**
1. Fill in the form on the left side
2. Enter: Name, Description, Price
3. Select: Veg/Non-Veg, Fast Prep flag
4. Enter: Stock Quantity
5. Click "Add Item"

**To Edit an Item:**
1. Click the edit icon next to the item
2. Modify the details
3. Click "Update Item"

**To Update Stock:**
1. Click the stock icon next to the item
2. Enter new quantity
3. Notifications are sent if item comes back in stock

#### Manage Orders
- URL: http://127.0.0.1:8000/admin-dashboard/orders/
- Features:
  - View all student orders
  - Filter by status (Pending, Preparing, Ready, Completed, Cancelled)
  - Update order status
  - See order details and items

**To Update Order Status:**
1. Click "Update" button on the order
2. Select new status from dropdown
3. Click "Update Status"
4. Student receives notification automatically

#### Manage Combos & Offers
- URL: http://127.0.0.1:8000/admin-dashboard/offers/
- Features:
  - Create new combos
  - Select multiple items for combo
  - Set combo price
  - Edit combos
  - Delete combos
  - Activate/Deactivate combos

**To Create a Combo:**
1. Fill in the form on the left
2. Enter: Name, Description, Combo Price
3. Select: Items to include (checkboxes)
4. Check "Is Active" to make it visible
5. Click "Create Combo"
6. All students receive notifications

### Django Admin Panel
- URL: http://127.0.0.1:8000/admin/
- Login with superuser credentials
- Full database management
- Advanced filtering and search

---

## User Roles

### Student (Regular User)
- `is_staff = False`
- Can register and login
- Can browse menu and filter items
- Can add items to cart
- Can place pre-orders
- Can view order history
- Can receive notifications
- Cannot access admin features

### Admin/Canteen Staff
- `is_staff = True`
- Can access admin dashboard
- Can manage menu items
- Can manage orders
- Can create combos and offers
- Can view all orders
- Can send notifications
- Can access Django admin panel

---

## File Structure Reference

```
smart_canteen/
│
├── smart_canteen/              # Project configuration
│   ├── __init__.py
│   ├── settings.py             # Django settings (database, apps, etc.)
│   ├── urls.py                 # Main URL routing
│   ├── wsgi.py                 # Production server config
│   └── asgi.py                 # Async server config
│
├── canteen/                    # Main application
│   ├── migrations/             # Database migrations
│   ├── management/
│   │   └── commands/
│   │       └── seed_data.py    # Command to load sample data
│   ├── templates/canteen/      # HTML templates
│   │   ├── base.html           # Base template with navbar
│   │   ├── home.html           # Home page
│   │   ├── menu.html           # Menu with filters
│   │   ├── cart.html           # Shopping cart
│   │   ├── checkout.html       # Checkout page
│   │   ├── orders.html         # Order history
│   │   ├── notifications.html  # Notifications
│   │   ├── login.html          # Login page
│   │   ├── register.html       # Registration page
│   │   ├── payment_success.html # Order confirmation
│   │   ├── admin_dashboard.html # Admin dashboard
│   │   ├── admin_items.html    # Manage items
│   │   ├── admin_orders.html   # Manage orders
│   │   └── admin_offers.html   # Manage combos
│   ├── static/canteen/
│   │   └── css/
│   │       └── styles.css      # Custom CSS (orange/blue theme)
│   ├── __init__.py
│   ├── admin.py                # Django admin configuration
│   ├── apps.py                 # App configuration
│   ├── forms.py                # Django forms
│   ├── models.py               # Database models
│   ├── notifications.py        # SMS notification functions
│   ├── signals.py              # Django signals
│   ├── urls.py                 # App URL patterns
│   └── views.py                # View functions
│
├── manage.py                   # Django management script
├── requirements.txt            # Python dependencies
├── README.md                   # Project documentation
├── SETUP_GUIDE.md             # This file
├── .gitignore                 # Git ignore rules
└── db.sqlite3                 # SQLite database (created after migration)
```

---

## Common Commands

### Database
```bash
# Create migrations
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Reset database (delete and recreate)
python manage.py migrate --reset

# Load sample data
python manage.py seed_data
```

### Server
```bash
# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8001

# Run on specific IP and port
python manage.py runserver 0.0.0.0:8000
```

### Admin
```bash
# Create superuser
python manage.py createsuperuser

# Change password
python manage.py changepassword username
```

### Static Files
```bash
# Collect static files (for production)
python manage.py collectstatic
```

### Shell
```bash
# Django shell for testing
python manage.py shell
```

---

## Troubleshooting

### Issue: "Port 8000 already in use"
**Solution:**
```bash
python manage.py runserver 8001
```

### Issue: "ModuleNotFoundError: No module named 'django'"
**Solution:**
```bash
pip install -r requirements.txt
```

### Issue: Database errors after changes
**Solution:**
```bash
# Delete db.sqlite3
rm db.sqlite3  # or delete manually on Windows

# Recreate database
python manage.py migrate
```

### Issue: Static files not loading
**Solution:**
```bash
python manage.py collectstatic --noinput
```

### Issue: "Permission denied" on manage.py
**Solution (Linux/Mac):**
```bash
chmod +x manage.py
```

### Issue: Migrations not found
**Solution:**
```bash
python manage.py makemigrations canteen
python manage.py migrate
```

---

## Testing the Application

### Test Student Flow
1. Register at `/register/`
2. Login at `/login/`
3. Browse menu at `/menu/`
4. Add items to cart
5. Go to `/cart/` and review
6. Checkout and select pickup time
7. View order in `/orders/`
8. Check notifications at `/notifications/`

### Test Admin Flow
1. Login with admin credentials
2. Go to `/admin-dashboard/`
3. Add a new menu item
4. Create a combo offer
5. View student orders
6. Update order status
7. Check notifications sent to students

---

## Performance Tips

1. **Use Database Indexing**: Already configured in models
2. **Cache Static Files**: Enable browser caching in production
3. **Optimize Queries**: Use `select_related()` and `prefetch_related()`
4. **Compress CSS/JS**: Use Django compressor in production
5. **Use CDN**: For static files in production

---

## Security Checklist

- [ ] Change `SECRET_KEY` in settings.py
- [ ] Set `DEBUG = False` in production
- [ ] Use environment variables for sensitive data
- [ ] Enable HTTPS in production
- [ ] Set secure cookies: `SESSION_COOKIE_SECURE = True`
- [ ] Set CSRF trusted origins
- [ ] Regular security updates: `pip install --upgrade django`
- [ ] Use strong admin password
- [ ] Implement rate limiting for login
- [ ] Regular database backups

---

## Next Steps

1. **Customize Theme**: Edit `canteen/static/canteen/css/styles.css`
2. **Add SMS Integration**: Update `canteen/notifications.py` with Twilio
3. **Add Email**: Configure email in `settings.py`
4. **Deploy**: Use Heroku, PythonAnywhere, or AWS
5. **Add Tests**: Create test cases in `tests.py`
6. **Monitor**: Set up logging and error tracking

---

## Support & Resources

- Django Documentation: https://docs.djangoproject.com/
- Django REST Framework: https://www.django-rest-framework.org/
- Bootstrap 5: https://getbootstrap.com/
- SQLite: https://www.sqlite.org/

---

**Last Updated**: 2024
**Django Version**: 4.2.7
**Python Version**: 3.8+

# Smart Canteen Management System

A comprehensive Django-based web application for managing a college canteen's menu, pre-orders, and inventory.

## Features

- **Student Pre-ordering**: Students can browse the menu, add items to cart, and pre-order food
- **Menu Management**: Admins can add, edit, and delete menu items
- **Stock Management**: Track inventory and mark items in/out of stock
- **Combos & Offers**: Create special combo offers and promotions
- **Order Management**: Track order status from pending to completion
- **Notifications**: Real-time alerts for stock updates and new offers
- **SMS Integration**: Placeholder for SMS notifications (ready for Twilio integration)
- **User Authentication**: Separate login for students and admin staff
- **Responsive Design**: Mobile-friendly interface with orange/blue theme

## Project Structure

```
smart_canteen/
├── smart_canteen/          # Project configuration
│   ├── settings.py         # Django settings
│   ├── urls.py             # Main URL configuration
│   ├── wsgi.py             # WSGI application
│   └── asgi.py             # ASGI application
├── canteen/                # Main app
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── forms.py            # Django forms
│   ├── urls.py             # App URL patterns
│   ├── admin.py            # Django admin configuration
│   ├── notifications.py    # Notification functions
│   ├── signals.py          # Django signals
│   ├── templates/canteen/  # HTML templates
│   └── static/canteen/     # CSS and static files
├── manage.py               # Django management script
└── db.sqlite3              # SQLite database (created after migration)
```

## Installation & Setup

### 1. Prerequisites
- Python 3.8+
- pip (Python package manager)

### 2. Create Virtual Environment (Optional but Recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Django

```bash
pip install django
```

### 4. Navigate to Project Directory

```bash
cd smart_canteen
```

### 5. Run Migrations

```bash
python manage.py migrate
```

This will create the SQLite database and all necessary tables.

### 6. Create Superuser (Admin Account)

```bash
python manage.py createsuperuser
```

Follow the prompts to create an admin account. Example:
- Username: admin
- Email: admin@example.com
- Password: (enter a secure password)

**Important**: Make sure to mark this user as staff when creating through the admin panel.

### 7. Create Sample Data (Optional)

You can add sample menu items through the Django admin or through the admin dashboard.

### 8. Run Development Server

```bash
python manage.py runserver
```

The application will be available at: `http://127.0.0.1:8000/`

## Usage

### For Students

1. **Register**: Click "Register" and create an account with email, name, and phone number
2. **Browse Menu**: Visit the Menu page to see available items
3. **Filter & Search**: Use filters for veg/non-veg, price, and fast preparation
4. **Add to Cart**: Select items and quantities, add to cart
5. **Checkout**: Proceed to checkout, select pickup time, and confirm order
6. **Track Orders**: View order status in "My Orders" section
7. **Notifications**: Check notifications for stock updates and new offers

### For Admin/Canteen Staff

1. **Login**: Use admin credentials to log in
2. **Admin Dashboard**: Access the admin dashboard from the navbar
3. **Manage Items**: 
   - Add new menu items with price, type (veg/non-veg), and fast prep flag
   - Edit existing items
   - Update stock quantities
   - Delete items
4. **View Orders**: See all student orders and update their status
5. **Create Offers**: Create combo offers combining multiple items
6. **Monitor Stock**: Check low-stock items and refill notifications

## Default Menu Items (Seed Data)

The following items are available as examples:

- Biryani – ₹100 (Non-Veg)
- Fried Rice – ₹60 (Veg)
- Cold Drink – ₹20 (Veg)
- Burger – ₹70 (Veg)
- Pizza – ₹80 (Veg)
- Water Bottle – ₹20 (Veg)

You can add more items through the admin dashboard.

## Database Models

### Item
- name, description, price
- is_veg, is_fast_prep
- stock_quantity, in_stock
- image_url
- created_at, updated_at

### Order
- user (FK to User)
- pickup_time
- status (Pending, Preparing, Ready, Completed, Cancelled)
- total_amount
- notes
- created_at, updated_at

### OrderItem
- order (FK to Order)
- item (FK to Item)
- quantity
- price_at_order

### ComboOffer
- name, description
- items (M2M to Item)
- combo_price
- is_active
- created_at, updated_at

### Notification
- user (FK to User)
- title, message
- notification_type (STOCK, OFFER, COMBO, ORDER)
- is_read
- created_at

### StudentProfile
- user (OneToOne to User)
- phone_number
- created_at

## URL Routes

### Public Routes
- `/` – Home page
- `/menu/` – Menu with filters
- `/register/` – Student registration
- `/login/` – Student login
- `/logout/` – Logout

### Student Routes (Login Required)
- `/cart/` – Shopping cart
- `/checkout/` – Checkout page
- `/orders/` – Order history
- `/notifications/` – Notifications list

### Admin Routes (Staff Only)
- `/admin-dashboard/` – Admin dashboard
- `/admin-dashboard/items/` – Manage menu items
- `/admin-dashboard/orders/` – Manage orders
- `/admin-dashboard/offers/` – Manage combos & offers

### Django Admin
- `/admin/` – Django admin panel

## Notifications & SMS

The system includes a notification module (`canteen/notifications.py`) with placeholder functions for SMS integration:

```python
send_sms(phone_number, message)
send_stock_alert(phone_number, item_name)
send_offer_alert(phone_number, offer_name)
send_order_status_update(phone_number, order_id, status)
```

### To Integrate Real SMS (Twilio):

1. Install Twilio SDK:
   ```bash
   pip install twilio
   ```

2. Update `canteen/notifications.py` with your Twilio credentials

3. Uncomment and modify the Twilio code in the `send_sms()` function

## Customization

### Theme Colors
Edit `canteen/static/canteen/css/styles.css`:
- Primary Color (Orange): `#FF9800`
- Secondary Color (Blue): `#1976D2`
- Background: `#ffffff`

### Pickup Time Slots
Edit `canteen/forms.py` in the `CheckoutForm` class to add/modify pickup time options.

### Email Configuration
To enable email notifications, update `smart_canteen/settings.py`:

```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'
```

## Troubleshooting

### Database Issues
If you encounter database errors, reset the database:
```bash
# Delete db.sqlite3
rm db.sqlite3

# Run migrations again
python manage.py migrate
```

### Static Files Not Loading
```bash
python manage.py collectstatic
```

### Port Already in Use
```bash
python manage.py runserver 8001
```

## Security Notes

- Change `SECRET_KEY` in `settings.py` before production
- Set `DEBUG = False` in production
- Use environment variables for sensitive data
- Implement HTTPS in production
- Add CSRF protection (already enabled)

## Future Enhancements

- Real payment gateway integration
- Email notifications
- SMS integration with Twilio
- Mobile app
- Analytics dashboard
- Loyalty points system
- Dietary preferences
- Allergen information
- Real-time order tracking with WebSockets

## Support

For issues or questions, please refer to the Django documentation:
- https://docs.djangoproject.com/

## License

This project is open source and available for educational purposes.

---

**Created**: 2024
**Framework**: Django 4.x
**Database**: SQLite
**Python**: 3.8+

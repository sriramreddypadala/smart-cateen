from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models import Item, Order, OrderItem, ComboOffer, Notification, StudentProfile


class ItemModelTest(TestCase):
    """Test Item model"""
    
    def setUp(self):
        self.item = Item.objects.create(
            name='Test Item',
            description='Test Description',
            price=100.00,
            is_veg=True,
            is_fast_prep=True,
            stock_quantity=10,
            in_stock=True
        )
    
    def test_item_creation(self):
        """Test if item is created correctly"""
        self.assertEqual(self.item.name, 'Test Item')
        self.assertEqual(self.item.price, 100.00)
        self.assertTrue(self.item.is_veg)
        self.assertTrue(self.item.is_fast_prep)
        self.assertEqual(self.item.stock_quantity, 10)
    
    def test_item_string_representation(self):
        """Test item __str__ method"""
        self.assertEqual(str(self.item), 'Test Item')


class StudentProfileTest(TestCase):
    """Test StudentProfile model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
    
    def test_student_profile_creation(self):
        """Test if student profile is created with user"""
        profile = StudentProfile.objects.get(user=self.user)
        self.assertEqual(profile.user, self.user)


class OrderModelTest(TestCase):
    """Test Order model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.item = Item.objects.create(
            name='Test Item',
            price=100.00,
            stock_quantity=10,
            in_stock=True
        )
        from django.utils import timezone
        self.order = Order.objects.create(
            user=self.user,
            pickup_time=timezone.now(),
            total_amount=100.00,
            status='Pending'
        )
    
    def test_order_creation(self):
        """Test if order is created correctly"""
        self.assertEqual(self.order.user, self.user)
        self.assertEqual(self.order.total_amount, 100.00)
        self.assertEqual(self.order.status, 'Pending')
    
    def test_order_string_representation(self):
        """Test order __str__ method"""
        self.assertIn('Order', str(self.order))
        self.assertIn(str(self.user.username), str(self.order))


class ComboOfferTest(TestCase):
    """Test ComboOffer model"""
    
    def setUp(self):
        self.item1 = Item.objects.create(
            name='Item 1',
            price=50.00,
            stock_quantity=10,
            in_stock=True
        )
        self.item2 = Item.objects.create(
            name='Item 2',
            price=60.00,
            stock_quantity=10,
            in_stock=True
        )
        self.combo = ComboOffer.objects.create(
            name='Test Combo',
            description='Test combo description',
            combo_price=100.00,
            is_active=True
        )
        self.combo.items.add(self.item1, self.item2)
    
    def test_combo_creation(self):
        """Test if combo is created correctly"""
        self.assertEqual(self.combo.name, 'Test Combo')
        self.assertEqual(self.combo.combo_price, 100.00)
        self.assertTrue(self.combo.is_active)
    
    def test_combo_items(self):
        """Test if items are added to combo"""
        self.assertEqual(self.combo.items.count(), 2)
        self.assertIn(self.item1, self.combo.items.all())
        self.assertIn(self.item2, self.combo.items.all())


class NotificationTest(TestCase):
    """Test Notification model"""
    
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.notification = Notification.objects.create(
            user=self.user,
            title='Test Notification',
            message='Test message',
            notification_type='STOCK',
            is_read=False
        )
    
    def test_notification_creation(self):
        """Test if notification is created correctly"""
        self.assertEqual(self.notification.user, self.user)
        self.assertEqual(self.notification.title, 'Test Notification')
        self.assertEqual(self.notification.notification_type, 'STOCK')
        self.assertFalse(self.notification.is_read)


class ViewsTest(TestCase):
    """Test views"""
    
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.item = Item.objects.create(
            name='Test Item',
            price=100.00,
            stock_quantity=10,
            in_stock=True
        )
    
    def test_home_page(self):
        """Test home page loads"""
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'canteen/home.html')
    
    def test_menu_page(self):
        """Test menu page loads"""
        response = self.client.get('/menu/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'canteen/menu.html')
    
    def test_register_page(self):
        """Test register page loads"""
        response = self.client.get('/register/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'canteen/register.html')
    
    def test_login_page(self):
        """Test login page loads"""
        response = self.client.get('/login/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'canteen/login.html')
    
    def test_cart_page_requires_login(self):
        """Test cart page requires login"""
        response = self.client.get('/cart/')
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_cart_page_authenticated(self):
        """Test cart page for authenticated user"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/cart/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'canteen/cart.html')
    
    def test_orders_page_requires_login(self):
        """Test orders page requires login"""
        response = self.client.get('/orders/')
        self.assertEqual(response.status_code, 302)  # Redirect to login
    
    def test_orders_page_authenticated(self):
        """Test orders page for authenticated user"""
        self.client.login(username='testuser', password='testpass123')
        response = self.client.get('/orders/')
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'canteen/orders.html')


class AuthenticationTest(TestCase):
    """Test authentication"""
    
    def setUp(self):
        self.client = Client()
    
    def test_user_registration(self):
        """Test user registration"""
        response = self.client.post('/register/', {
            'first_name': 'Test',
            'last_name': 'User',
            'email': 'test@example.com',
            'phone_number': '9876543210',
            'password1': 'testpass123',
            'password2': 'testpass123'
        })
        # Check if user was created
        user = User.objects.filter(email='test@example.com').first()
        self.assertIsNotNone(user)
    
    def test_user_login(self):
        """Test user login"""
        User.objects.create_user(
            username='test@example.com',
            email='test@example.com',
            password='testpass123'
        )
        response = self.client.post('/login/', {
            'email': 'test@example.com',
            'password': 'testpass123'
        })
        # Check if user is authenticated
        self.assertTrue(response.wsgi_request.user.is_authenticated)

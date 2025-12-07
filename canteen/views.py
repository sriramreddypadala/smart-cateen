from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone
from datetime import datetime, timedelta
from decimal import Decimal

from .models import Item, Order, OrderItem, Notification, ComboOffer, StudentProfile
from .forms import (
    StudentRegistrationForm, ItemForm, ComboOfferForm, 
    OrderFilterForm, CheckoutForm
)
from .notifications import send_sms, send_stock_alert, send_offer_alert


def is_admin(user):
    """Check if user is a canteen admin"""
    return user.is_staff


def is_student(user):
    """Check if user is a student"""
    return not user.is_staff


# ==================== PUBLIC VIEWS ====================

def home(request):
    """Home page view"""
    context = {
        'featured_items': Item.objects.filter(in_stock=True)[:6],
        'active_offers': ComboOffer.objects.filter(is_active=True)[:3],
    }
    return render(request, 'canteen/home.html', context)


def menu(request):
    """Menu listing with filters and search"""
    items = Item.objects.all()
    
    # Search
    search_query = request.GET.get('search', '')
    if search_query:
        items = items.filter(Q(name__icontains=search_query) | Q(description__icontains=search_query))
    
    # Veg/Non-Veg filter
    veg_filter = request.GET.get('veg_filter', '')
    if veg_filter == 'veg':
        items = items.filter(is_veg=True)
    elif veg_filter == 'non_veg':
        items = items.filter(is_veg=False)
    
    # Fast prep filter
    fast_prep = request.GET.get('fast_prep', '')
    if fast_prep == 'on':
        items = items.filter(is_fast_prep=True)
    
    # Price sorting
    price_sort = request.GET.get('price_sort', '')
    if price_sort == 'low_to_high':
        items = items.order_by('price')
    elif price_sort == 'high_to_low':
        items = items.order_by('-price')
    
    context = {
        'items': items,
        'search_query': search_query,
        'veg_filter': veg_filter,
        'fast_prep': fast_prep,
        'price_sort': price_sort,
        'combos': ComboOffer.objects.filter(is_active=True),
    }
    return render(request, 'canteen/menu.html', context)


# ==================== AUTHENTICATION VIEWS ====================

def register(request):
    """Student registration view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login')
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, f"{field}: {error}")
    else:
        form = StudentRegistrationForm()
    
    return render(request, 'canteen/register.html', {'form': form})


def login_view(request):
    """Student login view"""
    if request.user.is_authenticated:
        return redirect('home')
    
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, f'Welcome back, {user.first_name}!')
            return redirect('home')
        else:
            messages.error(request, 'Invalid email or password.')
    
    return render(request, 'canteen/login.html')


def logout_view(request):
    """Logout view"""
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('home')


# ==================== CART VIEWS ====================

@login_required(login_url='login')
def cart(request):
    """Cart page view"""
    cart_data = request.session.get('cart', {})
    cart_items = []
    total_amount = Decimal('0.00')
    
    for item_id, quantity in cart_data.items():
        try:
            item = Item.objects.get(id=item_id)
            item_total = item.price * quantity
            total_amount += item_total
            cart_items.append({
                'item': item,
                'quantity': quantity,
                'item_total': item_total,
            })
        except Item.DoesNotExist:
            pass
    
    context = {
        'cart_items': cart_items,
        'total_amount': total_amount,
        'cart_count': len(cart_items),
    }
    return render(request, 'canteen/cart.html', context)


@login_required(login_url='login')
def add_to_cart(request, item_id):
    """Add item to cart"""
    item = get_object_or_404(Item, id=item_id)
    
    if not item.in_stock:
        messages.error(request, f'{item.name} is out of stock.')
        return redirect('menu')
    
    cart = request.session.get('cart', {})
    quantity = int(request.POST.get('quantity', 1))
    
    # Check if quantity exceeds stock
    if quantity > item.stock_quantity:
        messages.error(request, f'Only {item.stock_quantity} {item.name}(s) available.')
        return redirect('menu')
    
    item_id_str = str(item_id)
    if item_id_str in cart:
        cart[item_id_str] += quantity
    else:
        cart[item_id_str] = quantity
    
    request.session['cart'] = cart
    messages.success(request, f'{item.name} added to cart!')
    return redirect('menu')


@login_required(login_url='login')
def remove_from_cart(request, item_id):
    """Remove item from cart"""
    cart = request.session.get('cart', {})
    item_id_str = str(item_id)
    
    if item_id_str in cart:
        del cart[item_id_str]
        request.session['cart'] = cart
        messages.success(request, 'Item removed from cart.')
    
    return redirect('cart')


@login_required(login_url='login')
def update_cart_quantity(request, item_id):
    """Update quantity of item in cart"""
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        item = get_object_or_404(Item, id=item_id)
        
        if quantity > item.stock_quantity:
            messages.error(request, f'Only {item.stock_quantity} {item.name}(s) available.')
        elif quantity <= 0:
            return remove_from_cart(request, item_id)
        else:
            cart = request.session.get('cart', {})
            cart[str(item_id)] = quantity
            request.session['cart'] = cart
            messages.success(request, 'Cart updated.')
    
    return redirect('cart')


# ==================== CHECKOUT & ORDER VIEWS ====================

@login_required(login_url='login')
def checkout(request):
    """Checkout page with pickup time selection"""
    cart_data = request.session.get('cart', {})
    
    if not cart_data:
        messages.error(request, 'Your cart is empty.')
        return redirect('menu')
    
    # Calculate total
    total_amount = Decimal('0.00')
    cart_items = []
    
    for item_id, quantity in cart_data.items():
        try:
            item = Item.objects.get(id=item_id)
            item_total = item.price * quantity
            total_amount += item_total
            cart_items.append({
                'item': item,
                'quantity': quantity,
                'item_total': item_total,
            })
        except Item.DoesNotExist:
            pass
    
    if request.method == 'POST':
        form = CheckoutForm(request.POST)
        if form.is_valid():
            pickup_time_str = form.cleaned_data['pickup_time']
            notes = form.cleaned_data.get('notes', '')
            
            # Parse pickup time (assuming today)
            try:
                time_obj = datetime.strptime(pickup_time_str, '%H:%M').time()
                pickup_datetime = timezone.make_aware(
                    datetime.combine(timezone.now().date(), time_obj)
                )
            except ValueError:
                messages.error(request, 'Invalid pickup time.')
                return redirect('checkout')
            
            # Create order
            order = Order.objects.create(
                user=request.user,
                pickup_time=pickup_datetime,
                total_amount=total_amount,
                notes=notes,
                status='Pending'
            )
            
            # Create order items and reduce stock
            for item_id, quantity in cart_data.items():
                try:
                    item = Item.objects.get(id=item_id)
                    OrderItem.objects.create(
                        order=order,
                        item=item,
                        quantity=quantity,
                        price_at_order=item.price
                    )
                    
                    # Reduce stock
                    item.stock_quantity -= quantity
                    if item.stock_quantity <= 0:
                        item.in_stock = False
                    item.save()
                except Item.DoesNotExist:
                    pass
            
            # Clear cart
            request.session['cart'] = {}
            
            # Create notification for order
            Notification.objects.create(
                user=request.user,
                title='Order Confirmed',
                message=f'Your order #{order.id} has been placed. Pickup time: {pickup_datetime.strftime("%I:%M %p")}',
                notification_type='ORDER'
            )
            
            messages.success(request, 'Order placed successfully!')
            return redirect('payment_success', order_id=order.id)
    else:
        form = CheckoutForm()
    
    context = {
        'cart_items': cart_items,
        'total_amount': total_amount,
        'form': form,
    }
    return render(request, 'canteen/checkout.html', context)


def payment_success(request, order_id):
    """Mock payment success page"""
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'canteen/payment_success.html', {'order': order})


@login_required(login_url='login')
def orders(request):
    """Student's order history and upcoming pre-orders"""
    user_orders = Order.objects.filter(user=request.user).prefetch_related('items')
    
    context = {
        'orders': user_orders,
    }
    return render(request, 'canteen/orders.html', context)


# ==================== NOTIFICATION VIEWS ====================

@login_required(login_url='login')
def notifications(request):
    """Student notifications list"""
    user_notifications = Notification.objects.filter(user=request.user)
    
    # Mark as read
    if request.method == 'POST':
        notification_id = request.POST.get('notification_id')
        notification = get_object_or_404(Notification, id=notification_id, user=request.user)
        notification.is_read = True
        notification.save()
        return redirect('notifications')
    
    context = {
        'notifications': user_notifications,
        'unread_count': user_notifications.filter(is_read=False).count(),
    }
    return render(request, 'canteen/notifications.html', context)


@login_required(login_url='login')
def notification_count(request):
    """Get unread notification count (for AJAX)"""
    if request.user.is_authenticated:
        count = Notification.objects.filter(user=request.user, is_read=False).count()
        return render(request, 'canteen/notification_count.html', {'count': count})
    return render(request, 'canteen/notification_count.html', {'count': 0})


# ==================== ADMIN VIEWS ====================

@login_required(login_url='login')
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Admin dashboard"""
    total_orders = Order.objects.count()
    pending_orders = Order.objects.filter(status='Pending').count()
    ready_orders = Order.objects.filter(status='Ready').count()
    total_items = Item.objects.count()
    low_stock_items = Item.objects.filter(stock_quantity__lt=5)
    
    context = {
        'total_orders': total_orders,
        'pending_orders': pending_orders,
        'ready_orders': ready_orders,
        'total_items': total_items,
        'low_stock_items': low_stock_items,
    }
    return render(request, 'canteen/admin_dashboard.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def admin_items(request):
    """Manage menu items"""
    items = Item.objects.all()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            form = ItemForm(request.POST)
            if form.is_valid():
                form.save()
                messages.success(request, 'Item added successfully!')
                return redirect('admin_items')
        elif action == 'edit':
            item_id = request.POST.get('item_id')
            item = get_object_or_404(Item, id=item_id)
            form = ItemForm(request.POST, instance=item)
            if form.is_valid():
                form.save()
                messages.success(request, 'Item updated successfully!')
                return redirect('admin_items')
        elif action == 'delete':
            item_id = request.POST.get('item_id')
            item = get_object_or_404(Item, id=item_id)
            item.delete()
            messages.success(request, 'Item deleted successfully!')
            return redirect('admin_items')
    
    # Check if editing
    edit_item = None
    edit_form = None
    if request.GET.get('edit'):
        edit_item = get_object_or_404(Item, id=request.GET.get('edit'))
        edit_form = ItemForm(instance=edit_item)
    
    add_form = ItemForm()
    
    context = {
        'items': items,
        'add_form': add_form,
        'edit_form': edit_form,
        'edit_item': edit_item,
    }
    return render(request, 'canteen/admin_items.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def admin_orders(request):
    """View and update orders"""
    orders = Order.objects.all().prefetch_related('items')
    
    # Filter by status
    status_filter = request.GET.get('status', '')
    if status_filter:
        orders = orders.filter(status=status_filter)
    
    if request.method == 'POST':
        action = request.POST.get('action')
        order_id = request.POST.get('order_id')
        order = get_object_or_404(Order, id=order_id)
        
        if action == 'update_status':
            new_status = request.POST.get('status')
            if new_status in dict(Order.STATUS_CHOICES):
                order.status = new_status
                order.save()
                
                # Send notification to student
                Notification.objects.create(
                    user=order.user,
                    title='Order Status Updated',
                    message=f'Your order #{order.id} is now {new_status}.',
                    notification_type='ORDER'
                )
                
                messages.success(request, f'Order status updated to {new_status}!')
    
    form = OrderFilterForm(request.GET)
    
    context = {
        'orders': orders,
        'form': form,
        'status_filter': status_filter,
    }
    return render(request, 'canteen/admin_orders.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def admin_offers(request):
    """Manage combos and offers"""
    offers = ComboOffer.objects.all()
    
    if request.method == 'POST':
        action = request.POST.get('action')
        
        if action == 'add':
            form = ComboOfferForm(request.POST)
            if form.is_valid():
                combo = form.save()
                
                # Send notification to all students
                all_students = StudentProfile.objects.all()
                for student_profile in all_students:
                    Notification.objects.create(
                        user=student_profile.user,
                        title='New Offer Available!',
                        message=f'Check out our new combo: {combo.name} at ₹{combo.combo_price}',
                        notification_type='COMBO'
                    )
                    
                    # Send SMS if phone number available
                    if student_profile.phone_number:
                        send_offer_alert(student_profile.phone_number, combo.name)
                
                messages.success(request, 'Combo/Offer created and notifications sent!')
                return redirect('admin_offers')
        elif action == 'edit':
            offer_id = request.POST.get('offer_id')
            offer = get_object_or_404(ComboOffer, id=offer_id)
            form = ComboOfferForm(request.POST, instance=offer)
            if form.is_valid():
                form.save()
                messages.success(request, 'Combo/Offer updated successfully!')
                return redirect('admin_offers')
        elif action == 'delete':
            offer_id = request.POST.get('offer_id')
            offer = get_object_or_404(ComboOffer, id=offer_id)
            offer.delete()
            messages.success(request, 'Combo/Offer deleted successfully!')
            return redirect('admin_offers')
    
    # Check if editing
    edit_offer = None
    edit_form = None
    if request.GET.get('edit'):
        edit_offer = get_object_or_404(ComboOffer, id=request.GET.get('edit'))
        edit_form = ComboOfferForm(instance=edit_offer)
    
    add_form = ComboOfferForm()
    
    context = {
        'offers': offers,
        'add_form': add_form,
        'edit_form': edit_form,
        'edit_offer': edit_offer,
    }
    return render(request, 'canteen/admin_offers.html', context)


@login_required(login_url='login')
@user_passes_test(is_admin)
def update_stock(request, item_id):
    """Update item stock"""
    item = get_object_or_404(Item, id=item_id)
    
    if request.method == 'POST':
        new_quantity = int(request.POST.get('stock_quantity', 0))
        old_quantity = item.stock_quantity
        
        item.stock_quantity = new_quantity
        
        # Check if item came back in stock
        if old_quantity == 0 and new_quantity > 0:
            item.in_stock = True
            
            # Send notifications to all students
            all_students = StudentProfile.objects.all()
            for student_profile in all_students:
                Notification.objects.create(
                    user=student_profile.user,
                    title='Item Back in Stock!',
                    message=f'{item.name} is now available!',
                    notification_type='STOCK'
                )
                
                # Send SMS if phone number available
                if student_profile.phone_number:
                    send_stock_alert(student_profile.phone_number, item.name)
        elif new_quantity == 0:
            item.in_stock = False
        
        item.save()
        messages.success(request, f'{item.name} stock updated to {new_quantity}!')
    
    return redirect('admin_items')

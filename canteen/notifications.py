"""
Notifications module for Smart Canteen Management System.
Handles SMS notifications and in-app alerts.
"""


def send_sms(phone_number, message):
    """
    Send SMS notification to a phone number.
    
    This is a stub function. In production, integrate with:
    - Twilio (https://www.twilio.com/)
    - AWS SNS (https://aws.amazon.com/sns/)
    - Other SMS providers
    
    Args:
        phone_number (str): Phone number to send SMS to
        message (str): Message content
    
    Returns:
        bool: True if SMS sent successfully, False otherwise
    """
    # TODO: Implement real SMS sending with Twilio or similar
    # Example with Twilio:
    # from twilio.rest import Client
    # account_sid = 'your_account_sid'
    # auth_token = 'your_auth_token'
    # client = Client(account_sid, auth_token)
    # message = client.messages.create(
    #     body=message,
    #     from_='+1234567890',
    #     to=phone_number
    # )
    # return message.sid is not None
    
    print(f"[SMS NOTIFICATION] To: {phone_number}")
    print(f"[SMS NOTIFICATION] Message: {message}")
    return True


def send_stock_alert(phone_number, item_name):
    """
    Send stock availability alert to student.
    
    Args:
        phone_number (str): Student's phone number
        item_name (str): Name of the item back in stock
    """
    message = f"Good news! {item_name} is now available in the canteen. Order now!"
    return send_sms(phone_number, message)


def send_offer_alert(phone_number, offer_name):
    """
    Send new offer/combo alert to student.
    
    Args:
        phone_number (str): Student's phone number
        offer_name (str): Name of the new offer/combo
    """
    message = f"New offer available: {offer_name}. Check it out in the menu!"
    return send_sms(phone_number, message)


def send_order_status_update(phone_number, order_id, status):
    """
    Send order status update to student.
    
    Args:
        phone_number (str): Student's phone number
        order_id (int): Order ID
        status (str): New order status
    """
    message = f"Your order #{order_id} is now {status}. Check the app for details!"
    return send_sms(phone_number, message)

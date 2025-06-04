import logging

logger = logging.getLogger(__name__)

def send_order_confirmation_email(order):
    """
    Placeholder for sending an order confirmation email.
    """
    # In a real implementation, this would use Django's email functions
    # or a third-party service like SendGrid, Mailgun, etc.
    logger.info(f"Notification Stub: Sending order confirmation email for Order ID: {order.id} to {order.user.email}")
    # Example:
    # subject = f"Your Order {order.id} has been confirmed!"
    # message = f"Dear {order.user.get_full_name()},\n\nYour order from {order.restaurant.name} has been confirmed..."
    # send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [order.user.email])
    pass

def send_order_status_update_email(order, old_status, new_status):
    """
    Placeholder for sending an order status update email.
    """
    logger.info(f"Notification Stub: Sending order status update for Order ID: {order.id}. Status changed from {old_status} to {new_status}.")
    pass

def send_order_shipped_sms(order): # Example for SMS
    """
    Placeholder for sending an order shipped SMS notification.
    """
    # In a real implementation, this would use an SMS gateway like Twilio.
    if order.user.phone_number:
        logger.info(f"Notification Stub: Sending order shipped SMS for Order ID: {order.id} to {order.user.phone_number}")
    else:
        logger.warning(f"Notification Stub: Cannot send SMS for Order ID: {order.id}, user has no phone number.")
    pass

# Add other notification functions as needed, e.g.:
# - send_password_reset_email(user, token)
# - send_new_user_welcome_email(user)
# - send_restaurant_new_order_alert(order, restaurant_contact_email)

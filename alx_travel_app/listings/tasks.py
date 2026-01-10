from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Booking

@shared_task
def send_booking_confirmation_email(booking_id):
    booking = Booking.objects.select_related('listing', 'user').get(id=booking_id)
    recipient = booking.user.email if booking.user and booking.user.email else settings.ADMIN_EMAIL
    subject = f"Booking Confirmation: {booking.listing.title}"
    message = (
        f"Your booking from {booking.check_in} to {booking.check_out} is confirmed. "
        f"Total price: {booking.total_price}."
    )
    from_email = settings.DEFAULT_FROM_EMAIL
    if recipient:
        send_mail(subject, message, from_email, [recipient], fail_silently=False)
    return {"booking_id": booking_id, "sent_to": recipient}

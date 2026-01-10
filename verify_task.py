import os
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'alx_travel_app.settings')

import django
django.setup()

from django.contrib.auth.models import User
from alx_travel_app.listings.models import Listing, Booking
from alx_travel_app.listings.tasks import send_booking_confirmation_email

user, _ = User.objects.get_or_create(username='testuser', defaults={'email': 'test@example.com'})
listing = Listing.objects.first()
if not listing:
    listing = Listing.objects.create(
        title='Test Listing',
        description='Test description',
        location='Test City',
        price_per_night=100,
        capacity=2,
        is_active=True,
    )

check_in = date.today() + timedelta(days=7)
check_out = check_in + timedelta(days=3)

booking = Booking.objects.create(
    listing=listing,
    user=user,
    check_in=check_in,
    check_out=check_out,
    guests=1,
    status=Booking.Status.CONFIRMED,
)

result = send_booking_confirmation_email.delay(booking.id)
print('Task dispatched. ID:', result.id)
print('Task return:', result.get(timeout=10))

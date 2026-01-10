from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet
from .models import Listing, Booking
from .serializers import ListingSerializer, BookingSerializer
from drf_yasg.utils import swagger_auto_schema
from .tasks import send_booking_confirmation_email

@swagger_auto_schema(
    method='get',
    operation_description="Welcome endpoint for ALX Travel App API"
)
@api_view(['GET'])
def welcome_view(request):
    """Welcome endpoint for the ALX Travel App API"""
    return Response({
        "message": "Welcome to ALX Travel App API",
        "status": "success"
    })

class ListingViewSet(ModelViewSet):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer

class BookingViewSet(ModelViewSet):
    queryset = Booking.objects.select_related("listing").all()
    serializer_class = BookingSerializer
    def perform_create(self, serializer):
        booking = serializer.save()
        send_booking_confirmation_email.delay(booking.id)

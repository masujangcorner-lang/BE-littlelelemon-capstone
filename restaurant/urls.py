from django.urls import path
from .views import MenuList, BookingList

urlpatterns = [
    path('menu/', MenuList.as_view()),
    path('bookings/', BookingList.as_view()),
]
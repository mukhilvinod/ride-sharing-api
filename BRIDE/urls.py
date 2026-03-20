from django.urls import path,include
from . import views

urlpatterns = [
    path('register/', views.register.as_view(), name='register'),
    path('users/',views.UserView.as_view(),name='users'),
    path('login/',views.LoginView.as_view(),name='login'),
    path('addRide/',views.RideAdd.as_view(),name='addRide'),
    path('allRides/',views.RidesAll.as_view(),name='allRides'),
    path('availableRides/',views.AvailableRides.as_view(),name='availableRides'),
    path('updateRide/<int:ride_id>/',views.updateRide.as_view(),name='updateRide'),
    path('updateLocation/<int:ride_id>/',views.UpdateLocation.as_view(),name='updateLocation'),
]
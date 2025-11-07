from django.urls import path
from . import views


urlpatterns = [
    path("", views.device_list, name="device_list"),
    path("<str:device_type>/<int:device_pin>/<str:action>/", views.control_device, name="control_device"),
    path("schedule", views.schedule_device_control, name="schedule")
]

from django import forms
from .models import DeviceSchedule

class DeviceScheduleForm(forms.ModelForm):
    class Meta:
        model = DeviceSchedule
        fields = ["device_type", "device_pin", "action", "hour", "minute"]

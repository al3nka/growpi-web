import logging
import os

from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
import requests

from growpi_web.services.device_service import DeviceService, DeviceControlError
from .forms import DeviceScheduleForm


device_service = DeviceService()

def device_list(request):
    devices = device_service.list_devices()
    return render(request, "devices.html", {"devices": devices})


def control_device(request, device_type, device_pin, action):
    try:
        success = device_service.control_device(device_type, device_pin, action)
        if success:
            return redirect(device_list)
        else:
            return HttpResponse('Error ', status=500)
    except ValueError as e:
        return HttpResponse(str(e), status=500)
    except DeviceControlError as e:
        return HttpResponse(f'Network/API error: {str(e)}')
    
    
def schedule_device_control(request):
    if request.method == "POST":
        form = DeviceScheduleForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("device_list")
    else:
        form = DeviceScheduleForm()
    return render(request, "schedule_device.html", {"form": form})

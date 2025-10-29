import os

from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
import requests

API_BASE = os.environ.get("CONTROLLER_API_URL", "http://localhost:8000")


def device_list(request):
    try:
        response = requests.get(f"{API_BASE}/devices")
        devices = response.json()
    except Exception as e:
        devices = []
        print("Error fetching devices:", e)

    return render(request, "devices.html", {"devices": devices})


def control_device(request, device_type, device_pin, action):
    if action not in ["start", "stop"]:
        return HttpResponse("Invalid action", status=400)

    try:
        response = requests.post(f"{API_BASE}/{device_type}/{device_pin}/{action}/")
        if response.status_code == 200:
            return redirect("device_list")
        else:
            return HttpResponse(f"Error: {response.text}", status=500)
    except Exception as e:
        return HttpResponse(f"Exception: {e}", status=500)

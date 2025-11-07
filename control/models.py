from django.db import models

from django.db import models
from django_celery_beat.models import PeriodicTask, CrontabSchedule
import json

class DeviceSchedule(models.Model):
    device_type = models.CharField(max_length=50)
    device_pin = models.CharField(max_length=10)
    action = models.CharField(max_length=10, choices=[("start", "Start"), ("stop", "Stop")])
    hour = models.IntegerField(default=8)
    minute = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        schedule, _ = CrontabSchedule.objects.get_or_create(
            hour=str(self.hour),
            minute=str(self.minute)
        )

        PeriodicTask.objects.update_or_create(
            name=f"control_{self.device_type}_{self.device_pin}_{self.id}",
            defaults={
                "crontab": schedule,
                "task": "control.tasks.control_device_task",
                "args": json.dumps([self.device_type, self.device_pin, self.action])
            }
        )

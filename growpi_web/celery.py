import os

from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'growpi_web.settings')

app = Celery('growpi_web')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

app.conf.timezone = 'UTC'
app.conf.beat_scheduler = 'django_celery_beat.schedulers:DatabaseScheduler'

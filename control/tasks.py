import logging

from celery import shared_task
from celery.exceptions import MaxRetriesExceededError
from requests.exceptions import RetryError

from growpi_web.services.device_service import DeviceService, DeviceControlError

logger = logging.getLogger()
# # # @app.task
# # def print_hello():
#     print(f"Hello! Time is {datetime.utcnow()}")

@shared_task(bind=True, max_retries=3)
def control_device_task(self, device_type: str, control_pin: int, action: str):
    logger.info('Start control device task')
    device_service = DeviceService()
    try:
        device_service.control_device(device_type, control_pin, action)
        return {"status": "success", "device": f"{device_type}:{control_pin}", "action": action}
    except (DeviceControlError, RetryError) as e:
        try:
            raise self.retry(exc=e)
        except self.MaxRetriesExceededError:
            return {"status": "failed", "device": f"{device_type}:{control_pin}", "action": action, "error": str(e)}
    except ValueError as e:
        return {"status": "failed", "error": str(e)}
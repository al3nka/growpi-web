import logging

from growpi_web.api_clients.base_client import BaseAPIClient
from growpi_web.api_clients.growpi_controller_client import GrowPIControllerAPIClient

logger = logging.getLogger()
class DeviceControlError(Exception):
    pass

class DeviceService:
    def __init__(self, client: BaseAPIClient = None):
        self.client = client or GrowPIControllerAPIClient()

    def list_devices(self):
        try:
            return self.client.get_devices()
        except Exception as e:
            print("Error fetching devices:", e)
            return []

    def control_device(self, device_type: str, device_pin: str, action: str):
        if action not in ["start", "stop"]:
            raise ValueError("Invalid action")
        try:
            response = self.client.control_device(device_type, device_pin, action)
            if response.status_code != 200:
                raise DeviceControlError(f'API returned {response.status_code}: {response.text}')
            return True
        except ValueError:
            pass
        # except Exception as e:
        #     print(f"Error controlling device on pin {device_pin}:", e)
        #     return False

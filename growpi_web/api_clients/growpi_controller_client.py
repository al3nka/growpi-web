import logging
import os

from growpi_web.api_clients.base_client import BaseAPIClient

logger = logging.getLogger()
class GrowPIControllerAPIClient(BaseAPIClient):
    base_url = os.environ.get('CONTROLLER_API_URL', 'http://localhost:8000')

    def get_devices(self):
        response = self.get('devices')
        response.raise_for_status()
        return response.json()

    def control_device(self, device_type: str, device_pin: str, action:str):
        endpoint = f'{device_type}/{device_pin}/{action}/'
        logger.info(f'Sending device control request to endpoint {endpoint}: {device_type}:{device_pin}, {action}')
        response = self.post(endpoint)
        logger.info(f"Received response: {response}")
        return response

from tenacity import retry, stop_after_attempt, wait_exponential
import requests
from requests import Response

class BaseAPIClient:
    base_url: str = ""
    headers: dict = {}
    timeout: int = 10

    def __init__(self, base_url: str = None, headers: dict = None):
        if base_url:
            self.base_url = base_url
        if headers:
            self.headers.update(headers)

    def _make_url(self, endpoint: str) -> str:
        return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"


    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=5),
    )
    def get(self, endpoint: str, params=None, **kwargs) -> Response:
        return requests.get(
            self._make_url(endpoint),
            headers=self.headers,
            params=params,
            timeout=self.timeout,
            **kwargs
        )

    # @retry(
        # stop=stop_after_attempt(3),
        # wait=wait_exponential(multiplier=1, min=1, max=5),
    # )
    def post(self, endpoint: str, data=None, json=None, **kwargs) -> Response:
        return requests.post(
            self._make_url(endpoint),
            headers=self.headers,
            data=data,
            json=json,
            timeout=self.timeout,
            **kwargs
        )

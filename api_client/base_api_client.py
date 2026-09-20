"""Base API Client encapsulating Playwright APIRequestContext with logging and observability."""

import time
from typing import Any, Dict, Optional

from playwright.sync_api import APIRequestContext, APIResponse

from utilities.logger_util import get_logger


class BaseAPIClient:
    """Base API client providing unified request execution, timing, and logging."""

    def __init__(self, request_context: APIRequestContext, base_url: str):
        self.request_context = request_context
        self.base_url = base_url.rstrip("/")
        self.logger = get_logger(self.__class__.__name__)

    def _full_url(self, endpoint: str) -> str:
        endpoint = endpoint.strip()
        if not endpoint.startswith("/"):
            endpoint = f"/{endpoint}"
        return f"{self.base_url}{endpoint}"

    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
    ) -> APIResponse:
        url = self._full_url(endpoint)
        self.logger.info(f"API GET -> {url} | Params: {params}")
        start = time.time()
        response = self.request_context.get(url, params=params, headers=headers)
        duration_ms = round((time.time() - start) * 1000, 2)
        self.logger.info(f"API GET Response <- [{response.status}] ({duration_ms}ms)")
        return response

    def post(self, endpoint: str, data: Optional[Any] = None, headers: Optional[Dict[str, str]] = None) -> APIResponse:
        url = self._full_url(endpoint)
        self.logger.info(f"API POST -> {url}")
        start = time.time()
        response = self.request_context.post(url, data=data, headers=headers)
        duration_ms = round((time.time() - start) * 1000, 2)
        self.logger.info(f"API POST Response <- [{response.status}] ({duration_ms}ms)")
        return response

    def put(self, endpoint: str, data: Optional[Any] = None, headers: Optional[Dict[str, str]] = None) -> APIResponse:
        url = self._full_url(endpoint)
        self.logger.info(f"API PUT -> {url}")
        start = time.time()
        response = self.request_context.put(url, data=data, headers=headers)
        duration_ms = round((time.time() - start) * 1000, 2)
        self.logger.info(f"API PUT Response <- [{response.status}] ({duration_ms}ms)")
        return response

    def patch(self, endpoint: str, data: Optional[Any] = None, headers: Optional[Dict[str, str]] = None) -> APIResponse:
        url = self._full_url(endpoint)
        self.logger.info(f"API PATCH -> {url}")
        start = time.time()
        response = self.request_context.patch(url, data=data, headers=headers)
        duration_ms = round((time.time() - start) * 1000, 2)
        self.logger.info(f"API PATCH Response <- [{response.status}] ({duration_ms}ms)")
        return response

    def delete(self, endpoint: str, headers: Optional[Dict[str, str]] = None) -> APIResponse:
        url = self._full_url(endpoint)
        self.logger.info(f"API DELETE -> {url}")
        start = time.time()
        response = self.request_context.delete(url, headers=headers)
        duration_ms = round((time.time() - start) * 1000, 2)
        self.logger.info(f"API DELETE Response <- [{response.status}] ({duration_ms}ms)")
        return response

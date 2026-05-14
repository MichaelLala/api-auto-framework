from time import perf_counter
from typing import Any

import httpx

from api_test_framework.core.logger import get_logger
from api_test_framework.models.response import ApiResponse


class ApiClient:
    def __init__(
        self,
        base_url: str,
        headers: dict[str, str] | None = None,
        timeout: float = 10,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.headers = headers or {}
        self.logger = get_logger()
        self._client = httpx.Client(
            base_url=self.base_url,
            headers=self.headers,
            timeout=timeout,
            transport=transport,
        )

    def request(
        self,
        method: str,
        path: str,
        headers: dict[str, str] | None = None,
        **kwargs: Any,
    ) -> ApiResponse:
        request_headers = {**self.headers, **(headers or {})}
        start = perf_counter()
        response = self._client.request(
            method=method,
            url=self._normalize_path(path),
            headers=request_headers,
            **kwargs,
        )
        elapsed_ms = (perf_counter() - start) * 1000

        self.logger.info(
            "%s %s -> %s %.2fms",
            method.upper(),
            response.url,
            response.status_code,
            elapsed_ms,
        )

        return ApiResponse(
            status_code=response.status_code,
            elapsed_ms=elapsed_ms,
            url=str(response.url),
            headers=dict(response.headers),
            response=response,
        )

    def get(self, path: str, **kwargs: Any) -> ApiResponse:
        return self.request("GET", path, **kwargs)

    def post(self, path: str, **kwargs: Any) -> ApiResponse:
        return self.request("POST", path, **kwargs)

    def put(self, path: str, **kwargs: Any) -> ApiResponse:
        return self.request("PUT", path, **kwargs)

    def patch(self, path: str, **kwargs: Any) -> ApiResponse:
        return self.request("PATCH", path, **kwargs)

    def delete(self, path: str, **kwargs: Any) -> ApiResponse:
        return self.request("DELETE", path, **kwargs)

    def close(self) -> None:
        self._client.close()

    def _normalize_path(self, path: str) -> str:
        if path.startswith("http://") or path.startswith("https://"):
            return path
        return "/" + path.lstrip("/")

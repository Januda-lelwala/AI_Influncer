from typing import Any

import httpx

from app.core.config import settings


class BufferAPIError(RuntimeError):
    def __init__(self, message: str, *, status_code: int | None = None, payload: dict[str, Any] | None = None):
        super().__init__(message)
        self.status_code = status_code
        self.payload = payload or {}


class BufferClient:
    def __init__(self, api_key: str | None = None, api_url: str | None = None) -> None:
        self.api_key = api_key or settings.buffer_api_key
        self.api_url = api_url or settings.buffer_api_url
        if not self.api_key:
            raise BufferAPIError("BUFFER_API_KEY is not configured")

    def execute(self, query: str, variables: dict[str, Any] | None = None) -> dict[str, Any]:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload: dict[str, Any] = {"query": query}
        if variables:
            payload["variables"] = variables

        with httpx.Client(timeout=30.0) as client:
            response = client.post(self.api_url, headers=headers, json=payload)

        try:
            data = response.json()
        except ValueError as exc:
            raise BufferAPIError(
                "Buffer returned a non-JSON response",
                status_code=response.status_code,
            ) from exc

        if response.status_code >= 400:
            raise BufferAPIError(
                _first_error_message(data) or response.text,
                status_code=response.status_code,
                payload=data,
            )

        if data.get("errors"):
            raise BufferAPIError(_first_error_message(data) or "Buffer GraphQL error", payload=data)

        return data["data"]


def _first_error_message(payload: dict[str, Any]) -> str | None:
    errors = payload.get("errors")
    if not errors:
        return None
    first = errors[0]
    if isinstance(first, dict):
        return first.get("message")
    return str(first)

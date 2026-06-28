from datetime import UTC, datetime

import pytest

from app.integrations.buffer.client import BufferAPIError
from app.integrations.buffer.schemas import BufferCreatePostRequest
from app.integrations.buffer.service import _post_input


def test_buffer_post_input_supports_scheduled_image_post() -> None:
    request = BufferCreatePostRequest(
        channel_id="channel_123",
        text="Scheduled caption",
        mode="customScheduled",
        due_at=datetime(2026, 7, 1, 10, 30, tzinfo=UTC),
        assets=[
            {
                "type": "image",
                "url": "https://cdn.example.com/image.jpg",
                "alt_text": "Generated campaign image",
            }
        ],
    )

    input_data = _post_input(request)

    assert input_data["channelId"] == "channel_123"
    assert input_data["mode"] == "customScheduled"
    assert input_data["dueAt"] == "2026-07-01T10:30:00Z"
    assert input_data["assets"][0]["image"]["url"] == "https://cdn.example.com/image.jpg"
    assert input_data["assets"][0]["image"]["metadata"]["altText"] == "Generated campaign image"


def test_buffer_post_input_requires_due_at_for_custom_schedule() -> None:
    request = BufferCreatePostRequest(
        channel_id="channel_123",
        text="Scheduled caption",
        mode="customScheduled",
    )

    with pytest.raises(BufferAPIError, match="due_at is required"):
        _post_input(request)

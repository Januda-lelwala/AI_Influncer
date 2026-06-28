from app.workers.celery_app import celery_app
from app.integrations.buffer.schemas import BufferCreatePostRequest
from app.integrations.buffer.service import create_post


@celery_app.task(name="publishing.publish_instagram_post", autoretry_for=(Exception,), retry_backoff=True)
def publish_instagram_post(post_id: int) -> None:
    """Publish an approved post through Instagram Graph API outside the HTTP request."""


@celery_app.task(name="publishing.publish_buffer_instagram_post", autoretry_for=(Exception,), retry_backoff=True)
def publish_buffer_instagram_post(
    channel_id: str,
    text: str,
    media_url: str | None = None,
    mode: str = "addToQueue",
    due_at: str | None = None,
    save_to_draft: bool = False,
) -> dict:
    """Create an Instagram post through Buffer from a background worker."""
    request = BufferCreatePostRequest(
        channel_id=channel_id,
        text=text,
        mode=mode,
        due_at=due_at,
        save_to_draft=save_to_draft,
        assets=[{"type": "image", "url": media_url}] if media_url else [],
    )
    return create_post(request)

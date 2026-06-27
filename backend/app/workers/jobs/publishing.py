from app.workers.celery_app import celery_app


@celery_app.task(name="publishing.publish_instagram_post", autoretry_for=(Exception,), retry_backoff=True)
def publish_instagram_post(post_id: int) -> None:
    """Publish an approved post through Instagram Graph API outside the HTTP request."""

from app.workers.celery_app import celery_app


@celery_app.task(name="analytics.fetch_instagram_metrics")
def fetch_instagram_metrics(post_id: int) -> None:
    """Fetch Instagram performance metrics for published posts."""

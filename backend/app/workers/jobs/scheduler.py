from app.workers.celery_app import celery_app


@celery_app.task(name="scheduler.enqueue_due_posts")
def enqueue_due_posts() -> None:
    """Find scheduled posts that are due and enqueue publish jobs."""

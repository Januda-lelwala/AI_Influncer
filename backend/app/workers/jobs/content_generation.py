from app.workers.celery_app import celery_app


@celery_app.task(name="content.generate_post_draft")
def generate_post_draft(post_id: int) -> None:
    """Run the agent workflow and persist a draft with generated media metadata."""

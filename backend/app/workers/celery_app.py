from celery import Celery

from app.core.config import settings

celery_app = Celery(
    "ai_influencer",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=[
        "app.workers.jobs.content_generation",
        "app.workers.jobs.publishing",
        "app.workers.jobs.scheduler",
        "app.workers.jobs.analytics",
    ],
)

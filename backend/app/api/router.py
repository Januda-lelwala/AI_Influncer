from fastapi import APIRouter

from app import agents, audit, auth, media, posts, scheduler, users
from app.integrations.buffer import router as buffer_router
from app.integrations.instagram import router as instagram_router

api_router = APIRouter()
api_router.include_router(auth.router.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router.router, prefix="/users", tags=["users"])
api_router.include_router(agents.router.router, prefix="/agents", tags=["agents"])
api_router.include_router(posts.router.router, prefix="/posts", tags=["posts"])
api_router.include_router(media.router.router, prefix="/media", tags=["media"])
api_router.include_router(scheduler.router.router, prefix="/scheduler", tags=["scheduler"])
api_router.include_router(audit.router.router, prefix="/audit", tags=["audit"])
api_router.include_router(
    instagram_router.router,
    prefix="/integrations/instagram",
    tags=["instagram"],
)
api_router.include_router(
    buffer_router.router,
    prefix="/integrations/buffer",
    tags=["buffer"],
)

from fastapi import APIRouter, HTTPException, Query, status

from app.integrations.buffer import service
from app.integrations.buffer.client import BufferAPIError
from app.integrations.buffer.schemas import BufferCreateIdeaRequest, BufferCreatePostRequest

router = APIRouter()


@router.get("/account")
def get_buffer_account() -> dict:
    return _call_buffer(service.get_account)


@router.get("/channels")
def list_buffer_channels(
    organization_id: str = Query(..., description="Buffer organization ID from /account"),
    instagram_only: bool = False,
) -> list[dict]:
    return _call_buffer(service.list_channels, organization_id, instagram_only=instagram_only)


@router.get("/instagram-channels")
def list_instagram_channels(
    organization_id: str = Query(..., description="Buffer organization ID from /account"),
) -> list[dict]:
    return _call_buffer(service.list_channels, organization_id, instagram_only=True)


@router.post("/posts")
def create_buffer_post(request: BufferCreatePostRequest) -> dict:
    return _call_buffer(service.create_post, request)


@router.post("/ideas")
def create_buffer_idea(request: BufferCreateIdeaRequest) -> dict:
    return _call_buffer(service.create_idea, request)


def _call_buffer(func, *args, **kwargs):
    try:
        return func(*args, **kwargs)
    except BufferAPIError as exc:
        raise HTTPException(
            status_code=exc.status_code or status.HTTP_502_BAD_GATEWAY,
            detail=str(exc),
        ) from exc

from fastapi import APIRouter

router = APIRouter()


@router.get("/{media_id}")
def get_media(media_id: int) -> dict[str, int | str]:
    return {"media_id": media_id, "status": "not_implemented"}

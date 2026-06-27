from fastapi import APIRouter

router = APIRouter()


@router.post("/generate")
def generate_post() -> dict[str, str]:
    return {"status": "queued"}


@router.post("/{post_id}/approve")
def approve_post(post_id: int) -> dict[str, int | str]:
    return {"post_id": post_id, "status": "not_implemented"}


@router.post("/{post_id}/schedule")
def schedule_post(post_id: int) -> dict[str, int | str]:
    return {"post_id": post_id, "status": "not_implemented"}


@router.post("/{post_id}/publish")
def publish_post(post_id: int) -> dict[str, int | str]:
    return {"post_id": post_id, "status": "queued"}

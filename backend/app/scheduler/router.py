from fastapi import APIRouter

router = APIRouter()


@router.get("/due-posts")
def list_due_posts() -> dict[str, str]:
    return {"status": "not_implemented"}

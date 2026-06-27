from fastapi import APIRouter

router = APIRouter()


@router.post("")
def create_agent() -> dict[str, str]:
    return {"status": "not_implemented"}


@router.get("")
def list_agents() -> dict[str, str]:
    return {"status": "not_implemented"}

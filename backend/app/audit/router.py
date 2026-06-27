from fastapi import APIRouter

router = APIRouter()


@router.get("")
def list_audit_logs() -> dict[str, str]:
    return {"status": "not_implemented"}

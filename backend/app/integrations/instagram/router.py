from fastapi import APIRouter

router = APIRouter()


@router.get("/oauth/start")
def start_oauth() -> dict[str, str]:
    return {"status": "not_implemented"}


@router.get("/oauth/callback")
def oauth_callback() -> dict[str, str]:
    return {"status": "not_implemented"}

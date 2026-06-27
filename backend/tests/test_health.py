from app.main import create_app


def test_app_can_be_created() -> None:
    app = create_app()
    assert app.title == "AI Influencer Agent Backend"

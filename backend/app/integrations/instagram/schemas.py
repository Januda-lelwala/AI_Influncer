from pydantic import BaseModel


class InstagramPublishResult(BaseModel):
    instagram_media_id: str

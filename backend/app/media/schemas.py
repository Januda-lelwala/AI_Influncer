from pydantic import BaseModel, HttpUrl


class MediaRead(BaseModel):
    id: int
    public_url: HttpUrl
    media_type: str

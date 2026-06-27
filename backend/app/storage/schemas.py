from pydantic import BaseModel, HttpUrl


class StoredObject(BaseModel):
    key: str
    public_url: HttpUrl
    content_type: str

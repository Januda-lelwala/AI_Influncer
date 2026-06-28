from datetime import datetime
from typing import Any, Literal

from pydantic import BaseModel, Field, HttpUrl


BufferPostMode = Literal["addToQueue", "customScheduled", "shareNow"]
BufferMediaType = Literal["image", "video"]
InstagramPostType = Literal["post", "story", "reel"]


class BufferChannel(BaseModel):
    id: str
    name: str
    displayName: str | None = None
    service: str
    avatar: str | None = None
    isQueuePaused: bool | None = None
    isDisconnected: bool | None = None
    isLocked: bool | None = None
    externalLink: str | None = None


class BufferMediaAsset(BaseModel):
    type: BufferMediaType = "image"
    url: HttpUrl
    alt_text: str | None = None
    thumbnail_url: HttpUrl | None = None


class BufferCreatePostRequest(BaseModel):
    channel_id: str
    text: str = Field(min_length=1)
    mode: BufferPostMode = "addToQueue"
    due_at: datetime | None = None
    save_to_draft: bool = False
    assets: list[BufferMediaAsset] = Field(default_factory=list)
    instagram_post_type: InstagramPostType = "post"
    instagram_first_comment: str | None = None
    instagram_should_share_to_feed: bool = True


class BufferCreateIdeaRequest(BaseModel):
    organization_id: str
    title: str | None = None
    text: str = Field(min_length=1)
    ai_assisted: bool = True
    services: list[str] = Field(default_factory=lambda: ["instagram"])


class BufferGraphQLResponse(BaseModel):
    data: dict[str, Any]

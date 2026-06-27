from datetime import datetime

from pydantic import BaseModel


class PostGenerateRequest(BaseModel):
    agent_id: int
    instagram_account_id: int | None = None
    topic: str | None = None


class SchedulePostRequest(BaseModel):
    scheduled_for: datetime

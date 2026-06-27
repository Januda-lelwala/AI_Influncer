from pydantic import BaseModel


class AgentCreate(BaseModel):
    name: str
    niche: str
    personality: str
    brand_guidelines: str | None = None

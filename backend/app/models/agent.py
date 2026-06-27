from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.db.base import Base


class Agent(Base):
    __tablename__ = "agents"

    id: Mapped[int] = mapped_column(primary_key=True)
    owner_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    name: Mapped[str] = mapped_column(String(120))
    niche: Mapped[str] = mapped_column(String(120))
    personality: Mapped[str] = mapped_column(Text)
    brand_guidelines: Mapped[str | None] = mapped_column(Text)
    auto_post_enabled: Mapped[bool] = mapped_column(Boolean, default=False)

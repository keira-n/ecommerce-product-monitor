from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.base import Base


class Retailer(Base):
    __tablename__ = "retailers"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(String(200))

    website: Mapped[str] = mapped_column(
        String(2048),
        unique=True,
    )

    country: Mapped[str | None] = mapped_column(String(2))

    is_active: Mapped[bool] = mapped_column(default=True)
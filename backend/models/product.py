from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.base import Base


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True)

    brand_id: Mapped[int | None] = mapped_column(
        ForeignKey("brands.id"),
        index=True,
    )

    name: Mapped[str] = mapped_column(String(500))

    model_number: Mapped[str | None] = mapped_column(
        String(150),
        index=True,
    )

    category: Mapped[str | None] = mapped_column(
        String(150)
    )

    description: Mapped[str | None] = mapped_column(Text)

    official_url: Mapped[str | None] = mapped_column(
        String(2048)
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )
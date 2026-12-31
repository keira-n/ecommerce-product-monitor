from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Numeric,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.base import Base


class PriceHistory(Base):
    __tablename__ = "price_history"

    id: Mapped[int] = mapped_column(primary_key=True)

    listing_id: Mapped[int] = mapped_column(
        ForeignKey("listings.id")
    )

    price: Mapped[Decimal] = mapped_column(
        Numeric(14, 2)
    )

    currency: Mapped[str] = mapped_column(String(3))

    shipping_cost: Mapped[Decimal | None] = mapped_column(
        Numeric(14, 2)
    )

    in_stock: Mapped[bool | None] = mapped_column()

    scraped_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
    )

    __table_args__ = (
        CheckConstraint("price >= 0"),
        CheckConstraint("shipping_cost >= 0"),
        Index(
            "ix_price_history_listing_time",
            "listing_id",
            "scraped_at",
        ),
    )
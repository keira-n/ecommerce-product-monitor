from sqlalchemy import ForeignKey, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.base import Base


class ProductId(Base):
    __tablename__ = "product_ids"

    id: Mapped[int] = mapped_column(primary_key=True)

    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id"),
        index=True,
    )

    identifier_type: Mapped[str] = mapped_column(
        String(50)
    )

    value: Mapped[str] = mapped_column(
        String(150),
        index=True,
    )

    __table_args__ = (
        UniqueConstraint(
            "product_id",
            "identifier_type",
            "value",
        ),
    )
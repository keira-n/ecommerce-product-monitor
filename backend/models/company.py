from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from backend.database.base import Base


class Company(Base):
    __tablename__ = "companies"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(250),
        unique=True,
    )

    official_website: Mapped[str | None] = mapped_column(
        String(2048)
    )

    country: Mapped[str | None] = mapped_column(
        String(2)
    )
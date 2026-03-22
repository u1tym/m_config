from sqlalchemy import Integer, PrimaryKeyConstraint, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class ConfigValue(Base):
    """Maps to config.value (shared user id = 0)."""

    __tablename__ = "value"
    __table_args__ = (PrimaryKeyConstraint("id", "keyword"), {"schema": "config"})

    id: Mapped[int] = mapped_column(Integer, nullable=False)
    keyword: Mapped[str] = mapped_column(Text, nullable=False)
    value: Mapped[str] = mapped_column(Text, nullable=False)

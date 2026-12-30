from datetime import datetime

from sqlalchemy import String, func, text, true
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class EquipmentType(Base):
    __tablename__ = "equipment_types"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)
    code_prefix: Mapped[str] = mapped_column(String(10), unique=True)
    next_number: Mapped[int] = mapped_column(server_default=text("1"))
    is_active: Mapped[bool] = mapped_column(server_default=true())
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
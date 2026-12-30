from datetime import datetime
from enum import StrEnum

from sqlalchemy import Enum, ForeignKey, String, UniqueConstraint, func, true
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class EquipmentStatus(StrEnum):
    AVAILABLE = "Available"
    DEPLOYED = "Deployed"
    DEFECTIVE = "Defective"


class Equipment(Base):
    __tablename__ = "equipment"
    __table_args__ = (UniqueConstraint("id", "type_id", name="uq_equipment_id_type"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    type_id: Mapped[int] = mapped_column(ForeignKey("equipment_types.id"), index=True)
    asset_code: Mapped[str] = mapped_column(String(20), unique=True)
    serial_number: Mapped[str | None] = mapped_column(String(100), unique=True)
    brand_model: Mapped[str | None] = mapped_column(String(100))
    status: Mapped[EquipmentStatus] = mapped_column(
        Enum(
            EquipmentStatus,
            name="equipment_status",
            native_enum=False,
            create_constraint=True,
            values_callable=lambda statuses: [status.value for status in statuses],
        ),
        server_default=EquipmentStatus.AVAILABLE.value,
        index=True,
    )
    is_active: Mapped[bool] = mapped_column(server_default=true())
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
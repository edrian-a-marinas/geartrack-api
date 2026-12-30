from datetime import datetime

from sqlalchemy import ForeignKey, ForeignKeyConstraint, Index, String, func, text
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base


class Assignment(Base):
    __tablename__ = "assignments"
    __table_args__ = (
        ForeignKeyConstraint(["equipment_id", "type_id"], ["equipment.id", "equipment.type_id"]),
        Index(
            "uq_assignments_active_equipment",
            "equipment_id",
            unique=True,
            sqlite_where=text("returned_at IS NULL"),
        ),
        Index(
            "uq_assignments_active_employee_type",
            "employee_id",
            "type_id",
            unique=True,
            sqlite_where=text("returned_at IS NULL"),
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    employee_id: Mapped[int] = mapped_column(ForeignKey("employees.id"), index=True)
    equipment_id: Mapped[int]
    type_id: Mapped[int]
    assigned_at: Mapped[datetime] = mapped_column(server_default=func.now())
    returned_at: Mapped[datetime | None]
    return_notes: Mapped[str | None] = mapped_column(String(500))
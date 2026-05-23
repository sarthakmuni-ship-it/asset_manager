from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Enum, Text
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from src.utils.db import Base

class CategoryEnum(str, enum.Enum):
    laptop = "laptop"
    phone = "phone"
    monitor = "monitor"
    accessory = "accessory"

class ConditionEnum(str, enum.Enum):
    new = "new"
    good = "good"
    fair = "fair"
    poor = "poor"

class StatusEnum(str, enum.Enum):
    available = "available"
    assigned = "assigned"
    under_maintenance = "under_maintenance"
    retired = "retired"

class AssetModel(Base):
    __tablename__ = "assets"
    
    id = Column(Integer, primary_key=True, index=True)
    asset_tag = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(255), nullable=False)
    category = Column(Enum(CategoryEnum), nullable=False)
    brand = Column(String(255))
    model = Column(String(255))
    serial_number = Column(String(255))
    purchase_date = Column(DateTime)
    condition = Column(Enum(ConditionEnum), nullable=False)
    status = Column(Enum(StatusEnum), default=StatusEnum.available, nullable=False)
    
    assignee_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    assignee = relationship("UserModel")

class AuditLogModel(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    asset_id = Column(Integer, ForeignKey("assets.id"), nullable=False)
    action = Column(String(255), nullable=False)
    performed_by_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    old_status = Column(Enum(StatusEnum), nullable=True)
    new_status = Column(Enum(StatusEnum), nullable=False)
    employee_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    timestamp = Column(DateTime, default=datetime.utcnow)
    notes = Column(Text, nullable=True)
    expected_return_date = Column(DateTime, nullable=True)

    asset = relationship("AssetModel")
    performed_by = relationship("UserModel", foreign_keys=[performed_by_id])
    employee = relationship("UserModel", foreign_keys=[employee_id])
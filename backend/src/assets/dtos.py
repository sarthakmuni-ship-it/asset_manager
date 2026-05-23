from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from src.assets.models import CategoryEnum, ConditionEnum, StatusEnum

class AssetCreate(BaseModel):
    asset_tag: str
    name: str
    category: CategoryEnum
    brand: Optional[str] = None
    model: Optional[str] = None
    serial_number: Optional[str] = None
    purchase_date: Optional[datetime] = None
    condition: ConditionEnum

class AssetUpdate(BaseModel):
    name: Optional[str] = None
    condition: Optional[ConditionEnum] = None
    # IT Admins can update these details, but status transitions (like assigning) 
    # will be handled by dedicated endpoints tomorrow.

class AssetResponse(BaseModel):
    id: int
    asset_tag: str
    name: str
    category: CategoryEnum
    brand: Optional[str]
    model: Optional[str]
    serial_number: Optional[str]
    purchase_date: Optional[datetime]
    condition: ConditionEnum
    status: StatusEnum
    assignee_id: Optional[int]

    class Config:
        from_attributes = True
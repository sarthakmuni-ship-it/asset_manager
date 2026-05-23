from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from src.utils.db import get_db
from src.utils.helpers import require_role, is_authenticated
from src.user.models import UserModel
from src.assets.dtos import AssetCreate, AssetUpdate, AssetResponse
from src.assets import controller

asset_routes = APIRouter(prefix="/assets", tags=["Assets"])

@asset_routes.post("/", response_model=AssetResponse, status_code=status.HTTP_201_CREATED)
async def create_asset(
    body: AssetCreate, 
    db: AsyncSession = Depends(get_db),
    user: UserModel = Depends(require_role(["it_admin"])) 
):
    return await controller.create_asset(body, db)

@asset_routes.get("/", response_model=List[AssetResponse])
async def list_assets(
    category: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    assignee: Optional[int] = Query(None),
    db: AsyncSession = Depends(get_db),
    user: UserModel = Depends(is_authenticated) # Any logged-in user can view assets
):
    return await controller.get_all_assets(db, category, status, assignee)

@asset_routes.put("/{id}", response_model=AssetResponse)
async def update_asset(
    id: int, 
    body: AssetUpdate, 
    db: AsyncSession = Depends(get_db),
    user: UserModel = Depends(require_role(["it_admin"])) # <-- Role Guard!
):
    return await controller.update_asset(id, body, db)
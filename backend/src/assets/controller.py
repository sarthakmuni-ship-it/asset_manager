from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.assets.models import AssetModel
from src.assets.dtos import AssetCreate, AssetUpdate

async def create_asset(body: AssetCreate, db: AsyncSession):
    
    stmt = select(AssetModel).where(AssetModel.asset_tag == body.asset_tag)
    result = await db.execute(stmt)
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Asset tag already exists")
    
    new_asset = AssetModel(**body.model_dump())
    
    db.add(new_asset)
    await db.commit()
    await db.refresh(new_asset)
    return new_asset

async def get_all_assets(db: AsyncSession, category: str = None, status_filter: str = None, assignee_id: int = None):
    stmt = select(AssetModel)
    
    if category:
        stmt = stmt.where(AssetModel.category == category)
    if status_filter:
        stmt = stmt.where(AssetModel.status == status_filter)
    if assignee_id is not None:
        stmt = stmt.where(AssetModel.assignee_id == assignee_id)
        
    result = await db.execute(stmt)
    return result.scalars().all()

async def update_asset(asset_id: int, body: AssetUpdate, db: AsyncSession):
    stmt = select(AssetModel).where(AssetModel.id == asset_id)
    result = await db.execute(stmt)
    asset = result.scalar_one_or_none()
    
    if not asset:
        raise HTTPException(status_code=404, detail="Asset update failed")
    
    update_data = body.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(asset, key, value)
        
    await db.commit()
    await db.refresh(asset)
    return asset
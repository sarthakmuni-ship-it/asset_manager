from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from src.utils.db import get_db
from src.user.dtos import UserSchema, UserResponseSchema, LoginSchema
from src.user import controller

auth_routes = APIRouter(prefix="/auth", tags=["Authentication"])

@auth_routes.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def register(body: UserSchema, db: AsyncSession = Depends(get_db)):
    return await controller.register(body, db)

@auth_routes.post("/login", status_code=status.HTTP_200_OK)   
async def login(body: LoginSchema, db: AsyncSession = Depends(get_db)):
    return await controller.login_user(body, db)
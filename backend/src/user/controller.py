from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.user.models import UserModel
from src.user.dtos import UserSchema, LoginSchema
from passlib.context import CryptContext
from src.utils.settings import settings
from datetime import datetime, timedelta
import jwt

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

async def register(body: UserSchema, db: AsyncSession):
    stmt = select(UserModel).where(UserModel.username == body.username)
    result = await db.execute(stmt)
    if result.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Username already exists")
    
    stmt_email = select(UserModel).where(UserModel.email == body.email)
    result_email = await db.execute(stmt_email)
    if result_email.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already exists")
    
    new_user = UserModel(
        name=body.name,
        username=body.username,
        hash_password=get_password_hash(body.password),
        email=body.email,
        role=body.role
    )
    
    db.add(new_user)
    await db.commit()
    await db.refresh(new_user)
    return new_user

async def login_user(body: LoginSchema, db: AsyncSession):
    stmt = select(UserModel).where(UserModel.username == body.username)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    
    if not user or not verify_password(body.password, user.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid username or password")
    
    exp_time = datetime.now() + timedelta(minutes=settings.EXP_TIME)
    token_data = {"_id": user.id, "role": user.role.value, "exp": exp_time}
    token = jwt.encode(token_data, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    
    return {"access_token": token, "token_type": "bearer"}
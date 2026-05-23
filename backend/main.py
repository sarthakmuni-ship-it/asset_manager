from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.utils.db import engine, Base

from src.user.router import auth_routes
from src.assets.router import asset_routes

@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(title="Asset Management System")

app.include_router(auth_routes)
app.include_router(asset_routes)

@app.get("/")
async def read_root():
    return {"message": "System is running with Domain-Driven Design!"}
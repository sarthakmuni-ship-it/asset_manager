from fastapi import FastAPI
from contextlib import asynccontextmanager
from src.utils.db import engine, Base
from src.user.router import auth_routes

@asynccontextmanager
async def lifespan(app: FastAPI):

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield  

app = FastAPI(title="Asset Management System")

app.include_router(auth_routes)

from sqlalchemy import Column, Integer, String, Enum
from src.utils.db import Base
import enum

class RoleEnum(str, enum.Enum):
    it_admin = "it_admin"
    manager = "manager"
    employee = "employee"

class UserModel(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    username = Column(String(255), unique=True, nullable=False, index=True)
    hash_password = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False)
    role = Column(Enum(RoleEnum), nullable=False)
from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), index=True)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)

# New User model for authentication and authorization

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False) 
    hashed_password = Column(String)
    role = Column(String, default="user")  # can be "user" or "admin"
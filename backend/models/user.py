from sqlalchemy import Column, Integer, String, DateTime, Enum
from datetime import datetime
from database import Base


class User(Base):
    __tablename__ = "users"

    id         = Column(Integer, primary_key=True, index=True)
    email      = Column(String, unique=True, nullable=False, index=True)
    username   = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role       = Column(Enum("user", "admin"), default="user")
    created_at = Column(DateTime, default=datetime.utcnow)

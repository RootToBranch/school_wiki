from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from database import Base


class School(Base):
    __tablename__ = "schools"

    id           = Column(Integer, primary_key=True, index=True)
    name         = Column(String(100), nullable=False, index=True)
    region       = Column(String(50))
    homepage_url = Column(String(200))
    created_at   = Column(DateTime, default=datetime.utcnow)


class SchoolPage(Base):
    """유저가 편집하는 위키 본문"""
    __tablename__ = "school_pages"

    id         = Column(Integer, primary_key=True, index=True)
    school_id  = Column(Integer, nullable=False, index=True)
    content    = Column(Text, default="")   # 현재 최신 내용
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

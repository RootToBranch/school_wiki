from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from datetime import datetime
from database import Base


class Revision(Base):
    """편집 이력 — 모든 변경사항을 누적 저장"""
    __tablename__ = "revisions"

    id             = Column(Integer, primary_key=True, index=True)
    school_id      = Column(Integer, ForeignKey("schools.id"), nullable=False, index=True)
    user_id        = Column(Integer, ForeignKey("users.id"), nullable=False)
    content_before = Column(Text, default="")
    content_after  = Column(Text, nullable=False)
    edit_summary   = Column(String(200), default="")
    created_at     = Column(DateTime, default=datetime.utcnow)

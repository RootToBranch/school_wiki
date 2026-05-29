from pydantic import BaseModel
from datetime import datetime

class RevisionOut(BaseModel):
    id: int
    school_id: int
    user_id: int
    content_before: str
    content_after: str
    edit_summary: str
    created_at: datetime

    class Config:
        from_attributes = True

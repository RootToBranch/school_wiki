from pydantic import BaseModel, HttpUrl
from typing import Optional

class SchoolCreate(BaseModel):
    name: str
    region: Optional[str] = None
    homepage_url: Optional[HttpUrl] = None

class SchoolOut(BaseModel):
    id: int
    name: str
    region: Optional[str]
    homepage_url: Optional[str]

    class Config:
        from_attributes = True

class PageEdit(BaseModel):
    content: str
    edit_summary: Optional[str] = ""

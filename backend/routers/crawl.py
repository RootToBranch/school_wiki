from fastapi import APIRouter, BackgroundTasks, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, HttpUrl
from database import get_db
from crawler.scraper_kangnam import crawl_and_init_page
from core.dependencies import get_current_user
from models.user import User

router = APIRouter(prefix="/crawl", tags=["crawl"])


class CrawlRequest(BaseModel):
    school_id: int
    url: HttpUrl


@router.post("/", summary="학교 홈페이지 크롤링 (최초 1회 초안 생성)")
async def trigger_crawl(
    body: CrawlRequest,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
    # current_user: User = Depends(get_current_user),
):
    background_tasks.add_task(
        crawl_and_init_page,
        school_id=body.school_id,
        url=str(body.url),
        db=db,
    )
    return {"status": "crawling_started", "school_id": body.school_id}

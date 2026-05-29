from fastapi import FastAPI, APIRouter

from database import engine, Base
from routers import auth, schools, revisions, crawl

# 테이블 자동 생성 (개발용, 운영에선 Alembic 사용)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="학교 정보 위키", version="1.0.0")

router = APIRouter(
    prefix="/api",
    tags=['api'],
    responses={404: {"description": "Not found"}}
)

router.include_router(auth.router)
router.include_router(schools.router)
router.include_router(revisions.router)
router.include_router(crawl.router)

app.include_router(router)


@app.get("/")
def root():
    return {"message": "학교 정보 위키 API"}

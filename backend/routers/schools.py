from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.school import School, SchoolPage
from models.revision import Revision
from schemas.school import SchoolCreate, SchoolOut, PageEdit
from schemas.revision import RevisionOut
from core.dependencies import get_current_user
from models.user import User

router = APIRouter(prefix="/schools", tags=["schools"])


@router.get("/", response_model=list[SchoolOut], summary="학교 목록 조회 / 검색")
def list_schools(q: str = None, db: Session = Depends(get_db)):
    query = db.query(School)
    if q:
        query = query.filter(School.name.contains(q) | School.region.contains(q))
    return query.all()


@router.post("/", response_model=SchoolOut, summary="학교 생성")
def create_school(
    body: SchoolCreate,
    db: Session = Depends(get_db),
    # current_user: User = Depends(get_current_user),
):
    # school = School(**body.model_dump())
    school = School(**body.model_dump(mode="json"))

    db.add(school)
    db.commit()
    db.refresh(school)
    # 빈 페이지 초안 생성
    existing_page = db.query(SchoolPage).filter(SchoolPage.school_id == school.id).first()
    if not existing_page:
        page = SchoolPage(school_id=school.id, content="")
        db.add(page)
        db.commit()

    return school

    # page = SchoolPage(school_id=school.id, content="")
    # db.add(page)
    # db.commit()
    # return school


@router.get("/{school_id}", summary="학교 위키 페이지 조회")
def get_school_page(school_id: int, db: Session = Depends(get_db)):
    school = db.query(School).filter(School.id == school_id).first()
    if not school:
        raise HTTPException(status_code=404, detail="학교 없음")
    page = db.query(SchoolPage).filter(SchoolPage.school_id == school_id).first()
    # return {"school": school, "content": page.content if page else ""}
    return {
        "school": SchoolOut.model_validate(school),
        "content": page.content if page else ""
    }



@router.put("/{school_id}", summary="위키 내용 편집")
def edit_school_page(
    school_id: int,
    body: PageEdit,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    page = db.query(SchoolPage).filter(SchoolPage.school_id == school_id).first()
    if not page:
        raise HTTPException(status_code=404, detail="페이지 없음")

    # 리비전 저장
    revision = Revision(
        school_id=school_id,
        user_id=current_user.id,
        content_before=page.content,
        content_after=body.content,
        edit_summary=body.edit_summary,
    )
    db.add(revision)

    # 현재 내용 업데이트
    page.content = body.content
    db.commit()
    return {"status": "ok", "revision_id": revision.id}


@router.delete("/{school_id}", summary="학교 삭제 (관리자 전용)")
def delete_school(
    school_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role != "admin":
        raise HTTPException(status_code=403, detail="관리자 권한 필요")
    school = db.query(School).filter(School.id == school_id).first()
    if not school:
        raise HTTPException(status_code=404, detail="학교 없음")
    db.delete(school)
    db.commit()
    return {"status": "deleted"}

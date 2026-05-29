from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.revision import Revision
from models.school import SchoolPage
from schemas.revision import RevisionOut
from core.dependencies import get_current_user
from models.user import User

router = APIRouter(prefix="/schools/{school_id}/revisions", tags=["revisions"])


@router.get("/", response_model=list[RevisionOut], summary="편집 이력 조회")
def get_revisions(school_id: int, db: Session = Depends(get_db)):
    return (
        db.query(Revision)
        .filter(Revision.school_id == school_id)
        .order_by(Revision.created_at.desc())
        .all()
    )


@router.post("/{revision_id}/rollback", summary="특정 리비전으로 되돌리기")
def rollback(
    school_id: int,
    revision_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    target = db.query(Revision).filter(
        Revision.id == revision_id, Revision.school_id == school_id
    ).first()
    if not target:
        raise HTTPException(status_code=404, detail="리비전 없음")

    page = db.query(SchoolPage).filter(SchoolPage.school_id == school_id).first()
    
    # 되돌리기도 새 리비전으로 기록
    new_rev = Revision(
        school_id=school_id,
        user_id=current_user.id,
        content_before=page.content,
        content_after=target.content_before,
        edit_summary=f"리비전 #{revision_id}으로 되돌리기",
    )
    db.add(new_rev)
    page.content = target.content_before
    db.commit()
    return {"status": "rolled_back", "new_revision_id": new_rev.id}

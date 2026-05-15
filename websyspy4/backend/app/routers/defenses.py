from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, auth
from ..database import get_db

router = APIRouter(prefix="/defenses", tags=["答辩管理"])


@router.post("/", response_model=schemas.DefenseResponse)
def create_defense(defense: schemas.DefenseCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("student", "admin"))):
    return crud.create_defense(db=db, defense=defense)


@router.get("/", response_model=List[schemas.DefenseResponse])
def read_defenses(skip: int = 0, limit: int = 100, student_id: int = None, defense_type: str = None, status: str = None, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    defenses = crud.get_defenses(db, skip=skip, limit=limit, student_id=student_id, defense_type=defense_type, status=status)
    return defenses


@router.get("/{defense_id}", response_model=schemas.DefenseResponse)
def read_defense(defense_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    defense = crud.get_defense(db, defense_id=defense_id)
    if defense is None:
        raise HTTPException(status_code=404, detail="答辩记录不存在")
    return defense


@router.put("/{defense_id}", response_model=schemas.DefenseResponse)
def update_defense(defense_id: int, defense_update: schemas.DefenseUpdate, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    defense = crud.update_defense(db, defense_id=defense_id, defense_update=defense_update)
    if defense is None:
        raise HTTPException(status_code=404, detail="答辩记录不存在")
    return defense


@router.delete("/{defense_id}", response_model=schemas.DefenseResponse)
def delete_defense(defense_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    defense = crud.delete_defense(db, defense_id=defense_id)
    if defense is None:
        raise HTTPException(status_code=404, detail="答辩记录不存在")
    return defense


@router.post("/{defense_id}/committee", response_model=schemas.DefenseCommitteeMemberResponse)
def add_defense_committee_member(defense_id: int, member: schemas.DefenseCommitteeMemberCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    member.defense_id = defense_id
    return crud.create_defense_committee_member(db=db, member=member)


@router.get("/{defense_id}/committee", response_model=List[schemas.DefenseCommitteeMemberResponse])
def read_defense_committee(defense_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    members = crud.get_defense_committee_members(db, defense_id=defense_id)
    return members


@router.delete("/committee/{member_id}", response_model=schemas.DefenseCommitteeMemberResponse)
def delete_defense_committee_member(member_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    member = crud.delete_defense_committee_member(db, member_id=member_id)
    if member is None:
        raise HTTPException(status_code=404, detail="委员会成员不存在")
    return member

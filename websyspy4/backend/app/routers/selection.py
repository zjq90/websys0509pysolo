from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, auth
from ..database import get_db

router = APIRouter(prefix="/selection", tags=["师生互选"])


@router.post("/schedules", response_model=schemas.SelectionScheduleResponse)
def create_selection_schedule(schedule: schemas.SelectionScheduleCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    return crud.create_selection_schedule(db=db, schedule=schedule, created_by=current_user.id)


@router.get("/schedules", response_model=List[schemas.SelectionScheduleResponse])
def read_selection_schedules(skip: int = 0, limit: int = 100, academic_year: str = None, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    schedules = crud.get_selection_schedules(db, skip=skip, limit=limit, academic_year=academic_year)
    return schedules


@router.get("/schedules/{schedule_id}", response_model=schemas.SelectionScheduleResponse)
def read_selection_schedule(schedule_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    schedule = crud.get_selection_schedule(db, schedule_id=schedule_id)
    if schedule is None:
        raise HTTPException(status_code=404, detail="互选计划不存在")
    return schedule


@router.put("/schedules/{schedule_id}", response_model=schemas.SelectionScheduleResponse)
def update_selection_schedule(schedule_id: int, schedule_update: schemas.SelectionScheduleUpdate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    schedule = crud.update_selection_schedule(db, schedule_id=schedule_id, schedule_update=schedule_update)
    if schedule is None:
        raise HTTPException(status_code=404, detail="互选计划不存在")
    return schedule


@router.delete("/schedules/{schedule_id}", response_model=schemas.SelectionScheduleResponse)
def delete_selection_schedule(schedule_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    schedule = crud.delete_selection_schedule(db, schedule_id=schedule_id)
    if schedule is None:
        raise HTTPException(status_code=404, detail="互选计划不存在")
    return schedule


@router.post("/apply", response_model=schemas.SelectionResponse)
def create_selection(selection: schemas.SelectionCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("student", "admin"))):
    return crud.create_selection(db=db, selection=selection)


@router.get("/applications", response_model=List[schemas.SelectionResponse])
def read_selections(skip: int = 0, limit: int = 100, schedule_id: int = None, student_id: int = None, supervisor_id: int = None, status: str = None, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    selections = crud.get_selections(db, skip=skip, limit=limit, schedule_id=schedule_id, student_id=student_id, supervisor_id=supervisor_id, status=status)
    return selections


@router.get("/applications/{selection_id}", response_model=schemas.SelectionResponse)
def read_selection(selection_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    selection = crud.get_selection(db, selection_id=selection_id)
    if selection is None:
        raise HTTPException(status_code=404, detail="申请不存在")
    return selection


@router.put("/applications/{selection_id}", response_model=schemas.SelectionResponse)
def update_selection(selection_id: int, selection_update: schemas.SelectionUpdate, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    selection = crud.update_selection(db, selection_id=selection_id, selection_update=selection_update)
    if selection is None:
        raise HTTPException(status_code=404, detail="申请不存在")
    return selection


@router.delete("/applications/{selection_id}", response_model=schemas.SelectionResponse)
def delete_selection(selection_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    selection = crud.delete_selection(db, selection_id=selection_id)
    if selection is None:
        raise HTTPException(status_code=404, detail="申请不存在")
    return selection


@router.post("/supervisions", response_model=schemas.SupervisionResponse)
def create_supervision(supervision: schemas.SupervisionCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    return crud.create_supervision(db=db, supervision=supervision)


@router.get("/supervisions", response_model=List[schemas.SupervisionResponse])
def read_supervisions(skip: int = 0, limit: int = 100, student_id: int = None, supervisor_id: int = None, status: str = None, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    supervisions = crud.get_supervisions(db, skip=skip, limit=limit, student_id=student_id, supervisor_id=supervisor_id, status=status)
    return supervisions


@router.put("/supervisions/{supervision_id}", response_model=schemas.SupervisionResponse)
def update_supervision(supervision_id: int, supervision_update: schemas.SupervisionUpdate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    supervision = crud.update_supervision(db, supervision_id=supervision_id, supervision_update=supervision_update)
    if supervision is None:
        raise HTTPException(status_code=404, detail="指导关系不存在")
    return supervision

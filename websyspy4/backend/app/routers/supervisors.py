from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from .. import schemas, crud, auth
from ..database import get_db

router = APIRouter(prefix="/supervisors", tags=["导师管理"])


@router.post("/", response_model=schemas.SupervisorResponse)
def create_supervisor(supervisor: schemas.SupervisorCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_supervisor = crud.get_supervisor_by_employee_id(db, employee_id=supervisor.employee_id)
    if db_supervisor:
        raise HTTPException(status_code=400, detail="工号已存在")
    return crud.create_supervisor(db=db, supervisor=supervisor)


@router.get("/", response_model=List[schemas.SupervisorResponse])
def read_supervisors(skip: int = 0, limit: int = 100, dept_id: int = None, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    supervisors = crud.get_supervisors(db, skip=skip, limit=limit, dept_id=dept_id)
    return supervisors


@router.get("/showcase", response_model=List[schemas.SupervisorResponse])
def read_showcase_supervisors(db: Session = Depends(get_db)):
    supervisors = crud.get_showcase_supervisors(db)
    return supervisors


@router.get("/{supervisor_id}", response_model=schemas.SupervisorResponse)
def read_supervisor(supervisor_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    db_supervisor = crud.get_supervisor(db, supervisor_id=supervisor_id)
    if db_supervisor is None:
        raise HTTPException(status_code=404, detail="导师不存在")
    return db_supervisor


@router.put("/{supervisor_id}", response_model=schemas.SupervisorResponse)
def update_supervisor(supervisor_id: int, supervisor_update: schemas.SupervisorUpdate, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    db_supervisor = crud.update_supervisor(db, supervisor_id=supervisor_id, supervisor_update=supervisor_update)
    if db_supervisor is None:
        raise HTTPException(status_code=404, detail="导师不存在")
    return db_supervisor


@router.delete("/{supervisor_id}", response_model=schemas.SupervisorResponse)
def delete_supervisor(supervisor_id: int, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_supervisor = crud.delete_supervisor(db, supervisor_id=supervisor_id)
    if db_supervisor is None:
        raise HTTPException(status_code=404, detail="导师不存在")
    return db_supervisor


@router.get("/{supervisor_id}/trainings", response_model=List[schemas.SupervisorTrainingResponse])
def read_supervisor_trainings(supervisor_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    trainings = crud.get_supervisor_trainings(db, supervisor_id=supervisor_id)
    return trainings


@router.post("/{supervisor_id}/trainings", response_model=schemas.SupervisorTrainingResponse)
def create_supervisor_training(supervisor_id: int, training: schemas.SupervisorTrainingCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    training.supervisor_id = supervisor_id
    return crud.create_supervisor_training(db=db, training=training)


@router.get("/{supervisor_id}/evaluations", response_model=List[schemas.SupervisorEvaluationResponse])
def read_supervisor_evaluations(supervisor_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    evaluations = crud.get_supervisor_evaluations(db, supervisor_id=supervisor_id)
    return evaluations


@router.post("/evaluations", response_model=schemas.SupervisorEvaluationResponse)
def create_supervisor_evaluation(evaluation: schemas.SupervisorEvaluationCreate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    return crud.create_supervisor_evaluation(db=db, evaluation=evaluation)


@router.put("/evaluations/{eval_id}", response_model=schemas.SupervisorEvaluationResponse)
def update_supervisor_evaluation(eval_id: int, eval_update: schemas.SupervisorEvaluationUpdate, db: Session = Depends(get_db), current_user=Depends(auth.require_role("admin"))):
    db_evaluation = crud.update_supervisor_evaluation(db, eval_id=eval_id, eval_update=eval_update)
    if db_evaluation is None:
        raise HTTPException(status_code=404, detail="评价不存在")
    return db_evaluation


@router.get("/{supervisor_id}/students", response_model=List[schemas.StudentResponse])
def read_supervisor_students(supervisor_id: int, db: Session = Depends(get_db), current_user=Depends(auth.get_current_active_user)):
    supervisions = crud.get_supervisions(db, supervisor_id=supervisor_id, status="active")
    return [s.student for s in supervisions]

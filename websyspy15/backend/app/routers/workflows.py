from typing import List, Optional
from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..database import get_db
from .. import models, schemas, auth

router = APIRouter(prefix="/api/workflows", tags=["审批流程管理"])


@router.get("/types", response_model=List[schemas.WorkflowTypeResponse])
async def get_workflow_types(
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    types = db.query(models.WorkflowType).filter(models.WorkflowType.is_active == True).all()
    return types


@router.post("/types", response_model=schemas.WorkflowTypeResponse, status_code=status.HTTP_201_CREATED)
async def create_workflow_type(
    type_in: schemas.WorkflowTypeCreate,
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    db_type = db.query(models.WorkflowType).filter(models.WorkflowType.code == type_in.code).first()
    if db_type:
        raise HTTPException(status_code=400, detail="Workflow type code already exists")
    db_type = models.WorkflowType(**type_in.dict())
    db.add(db_type)
    db.commit()
    db.refresh(db_type)
    return db_type


@router.get("", response_model=List[schemas.WorkflowResponse])
async def get_workflows(
    workflow_type_id: Optional[int] = None,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(models.Workflow).filter(models.Workflow.is_active == True)
    if workflow_type_id:
        query = query.filter(models.Workflow.workflow_type_id == workflow_type_id)
    workflows = query.order_by(models.Workflow.created_at.desc()).all()
    return workflows


@router.get("/{workflow_id}", response_model=schemas.WorkflowResponse)
async def get_workflow(
    workflow_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    workflow = db.query(models.Workflow).filter(models.Workflow.id == workflow_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    return workflow


@router.post("", response_model=schemas.WorkflowResponse, status_code=status.HTTP_201_CREATED)
async def create_workflow(
    workflow_in: schemas.WorkflowCreate,
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    workflow_type = db.query(models.WorkflowType).filter(
        models.WorkflowType.id == workflow_in.workflow_type_id,
        models.WorkflowType.is_active == True
    ).first()
    if not workflow_type:
        raise HTTPException(status_code=400, detail="Invalid workflow type")
    
    if workflow_in.is_default:
        db.query(models.Workflow).filter(
            models.Workflow.workflow_type_id == workflow_in.workflow_type_id
        ).update({"is_default": False})
    
    steps_data = workflow_in.dict().pop("steps")
    workflow = models.Workflow(
        workflow_type_id=workflow_in.workflow_type_id,
        name=workflow_in.name,
        description=workflow_in.description,
        is_default=workflow_in.is_default
    )
    db.add(workflow)
    db.flush()
    
    for step_data in steps_data:
        step = models.WorkflowStep(workflow_id=workflow.id, **step_data)
        db.add(step)
    
    db.commit()
    db.refresh(workflow)
    return workflow


@router.put("/{workflow_id}", response_model=schemas.WorkflowResponse)
async def update_workflow(
    workflow_id: int,
    workflow_update: schemas.WorkflowUpdate,
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    workflow = db.query(models.Workflow).filter(models.Workflow.id == workflow_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    if workflow_update.is_default and workflow_update.is_default != workflow.is_default:
        db.query(models.Workflow).filter(
            models.Workflow.workflow_type_id == workflow.workflow_type_id
        ).update({"is_default": False})
    
    if workflow_update.name:
        workflow.name = workflow_update.name
    if workflow_update.description is not None:
        workflow.description = workflow_update.description
    if workflow_update.is_default is not None:
        workflow.is_default = workflow_update.is_default
    if workflow_update.is_active is not None:
        workflow.is_active = workflow_update.is_active
    
    if workflow_update.steps is not None:
        db.query(models.WorkflowStep).filter(models.WorkflowStep.workflow_id == workflow_id).delete()
        for step_data in workflow_update.steps:
            step = models.WorkflowStep(workflow_id=workflow.id, **step_data)
            db.add(step)
    
    db.commit()
    db.refresh(workflow)
    return workflow


@router.delete("/{workflow_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workflow(
    workflow_id: int,
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    workflow = db.query(models.Workflow).filter(models.Workflow.id == workflow_id).first()
    if not workflow:
        raise HTTPException(status_code=404, detail="Workflow not found")
    
    workflow.is_active = False
    db.commit()
    return None


@router.get("/applications", response_model=List[schemas.ApplicationResponse])
async def get_applications(
    workflow_type_id: Optional[int] = None,
    status: Optional[str] = None,
    skip: int = 0,
    limit: int = 100,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    query = db.query(models.Application)
    
    if current_user.role == "postdoc":
        query = query.filter(models.Application.applicant_id == current_user.id)
    
    if workflow_type_id:
        query = query.filter(models.Application.workflow_type_id == workflow_type_id)
    if status:
        query = query.filter(models.Application.status == status)
    
    applications = query.order_by(models.Application.created_at.desc()).offset(skip).limit(limit).all()
    return applications


@router.get("/applications/pending-approval", response_model=List[schemas.ApplicationResponse])
async def get_pending_approvals(
    current_user: models.User = Depends(auth.require_admin),
    db: Session = Depends(get_db)
):
    applications = db.query(models.Application).filter(
        models.Application.status == "in_progress"
    ).order_by(models.Application.created_at.desc()).all()
    
    result = []
    for app in applications:
        current_approval = db.query(models.ApplicationApproval).filter(
            models.ApplicationApproval.application_id == app.id,
            models.ApplicationApproval.step_order == app.current_step,
            models.ApplicationApproval.status == "pending"
        ).first()
        if current_approval:
            result.append(app)
    
    return result


@router.post("/applications", response_model=schemas.ApplicationResponse, status_code=status.HTTP_201_CREATED)
async def create_application(
    app_in: schemas.ApplicationCreate,
    current_user: models.User = Depends(auth.require_postdoc),
    db: Session = Depends(get_db)
):
    workflow = db.query(models.Workflow).filter(
        models.Workflow.id == app_in.workflow_id,
        models.Workflow.is_active == True
    ).first()
    if not workflow:
        raise HTTPException(status_code=400, detail="Invalid workflow")
    
    if not workflow.steps:
        raise HTTPException(status_code=400, detail="Workflow has no steps")
    
    total_steps = len(workflow.steps)
    application = models.Application(
        applicant_id=current_user.id,
        workflow_type_id=app_in.workflow_type_id,
        workflow_id=app_in.workflow_id,
        title=app_in.title,
        content=app_in.content,
        current_step=1,
        total_steps=total_steps,
        status="in_progress"
    )
    db.add(application)
    db.flush()
    
    for step in workflow.steps:
        approval_record = models.ApplicationApproval(
            application_id=application.id,
            step_order=step.step_order,
            step_name=step.step_name
        )
        db.add(approval_record)
    
    db.commit()
    db.refresh(application)
    return application


@router.get("/applications/{application_id}", response_model=schemas.ApplicationResponse)
async def get_application(
    application_id: int,
    current_user: models.User = Depends(auth.get_current_active_user),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    if current_user.role == "postdoc" and application.applicant_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this application")
    
    return application


@router.post("/applications/{application_id}/approve", response_model=schemas.ApplicationResponse)
async def approve_application_step(
    application_id: int,
    action: schemas.ApplicationApprovalAction,
    current_user: models.User = Depends(auth.require_approval_permission),
    db: Session = Depends(get_db)
):
    application = db.query(models.Application).filter(models.Application.id == application_id).first()
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
    
    if application.status != "in_progress":
        raise HTTPException(status_code=400, detail="Application is not in progress")
    
    current_approval = db.query(models.ApplicationApproval).filter(
        models.ApplicationApproval.application_id == application_id,
        models.ApplicationApproval.step_order == application.current_step,
        models.ApplicationApproval.status == "pending"
    ).first()
    
    if not current_approval:
        raise HTTPException(status_code=400, detail="No pending approval step found")
    
    current_approval.status = action.status
    current_approval.approver_id = current_user.id
    current_approval.comment = action.comment
    current_approval.approval_time = datetime.utcnow()
    
    if action.status == "rejected":
        application.status = "rejected"
        application.completion_time = datetime.utcnow()
    elif action.status == "approved":
        if application.current_step >= application.total_steps:
            application.status = "approved"
            application.completion_time = datetime.utcnow()
        else:
            application.current_step += 1
    
    db.commit()
    db.refresh(application)
    return application

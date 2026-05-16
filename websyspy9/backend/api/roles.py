from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Role, RolePermission, Permission
from schemas.schemas import Role as RoleSchema, RoleCreate, RoleUpdate, RolePermissionCreate
from config.deps import get_current_active_user

router = APIRouter(prefix="/roles")


@router.get("/", response_model=List[RoleSchema])
def get_roles(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    roles = db.query(Role).offset(skip).limit(limit).all()
    return roles


@router.get("/{role_id}", response_model=RoleSchema)
def get_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="角色不存在")
    return role


@router.post("/", response_model=RoleSchema)
def create_role(
    role_in: RoleCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_role = db.query(Role).filter(Role.code == role_in.code).first()
    if db_role:
        raise HTTPException(status_code=400, detail="角色编码已存在")
    
    role = Role(**role_in.model_dump())
    db.add(role)
    db.commit()
    db.refresh(role)
    return role


@router.put("/{role_id}", response_model=RoleSchema)
def update_role(
    role_id: int,
    role_in: RoleUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    update_data = role_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(role, field, value)
    
    db.commit()
    db.refresh(role)
    return role


@router.delete("/{role_id}")
def delete_role(
    role_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    role = db.query(Role).filter(Role.id == role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="角色不存在")
    if role.is_system:
        raise HTTPException(status_code=400, detail="系统角色不能删除")
    
    db.query(RolePermission).filter(RolePermission.role_id == role_id).delete()
    db.delete(role)
    db.commit()
    return {"message": "删除成功"}


@router.post("/permissions")
def assign_permissions(
    rp_in: RolePermissionCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    role = db.query(Role).filter(Role.id == rp_in.role_id).first()
    if not role:
        raise HTTPException(status_code=404, detail="角色不存在")
    
    db.query(RolePermission).filter(RolePermission.role_id == rp_in.role_id).delete()
    
    for perm_id in rp_in.permission_ids:
        perm = db.query(Permission).filter(Permission.id == perm_id).first()
        if perm:
            rp = RolePermission(role_id=rp_in.role_id, permission_id=perm_id)
            db.add(rp)
    
    db.commit()
    return {"message": "权限分配成功"}


@router.get("/{role_id}/permissions")
def get_role_permissions(
    role_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    role_perms = db.query(RolePermission).filter(RolePermission.role_id == role_id).all()
    perm_ids = [rp.permission_id for rp in role_perms]
    
    permissions = db.query(Permission).filter(Permission.id.in_(perm_ids)).all()
    return permissions

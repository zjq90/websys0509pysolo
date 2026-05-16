from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import Permission
from config.deps import get_current_active_user

router = APIRouter(prefix="/permissions")


@router.get("/")
def get_permissions(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    permissions = db.query(Permission).order_by(Permission.sort_order).offset(skip).limit(limit).all()
    return permissions


@router.get("/tree")
def get_permission_tree(
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    all_perms = db.query(Permission).filter(Permission.is_active == True).order_by(Permission.sort_order).all()
    
    perm_dict = {}
    root_perms = []
    
    for perm in all_perms:
        perm_data = {
            "id": perm.id,
            "name": perm.name,
            "code": perm.code,
            "type": perm.type,
            "path": perm.path,
            "icon": perm.icon,
            "sort_order": perm.sort_order,
            "children": []
        }
        perm_dict[perm.id] = perm_data
        
        if perm.parent_id is None:
            root_perms.append(perm_data)
        else:
            if perm.parent_id in perm_dict:
                perm_dict[perm.parent_id]["children"].append(perm_data)
    
    return root_perms


@router.get("/{perm_id}")
def get_permission(
    perm_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    permission = db.query(Permission).filter(Permission.id == perm_id).first()
    if not permission:
        raise HTTPException(status_code=404, detail="权限不存在")
    return permission


@router.post("/")
def create_permission(
    name: str,
    code: str,
    type: str = None,
    parent_id: int = None,
    path: str = None,
    icon: str = None,
    sort_order: int = 0,
    is_active: bool = True,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_perm = db.query(Permission).filter(Permission.code == code).first()
    if db_perm:
        raise HTTPException(status_code=400, detail="权限编码已存在")
    
    permission = Permission(
        name=name,
        code=code,
        type=type,
        parent_id=parent_id,
        path=path,
        icon=icon,
        sort_order=sort_order,
        is_active=is_active
    )
    db.add(permission)
    db.commit()
    db.refresh(permission)
    return permission


@router.put("/{perm_id}")
def update_permission(
    perm_id: int,
    name: str = None,
    code: str = None,
    type: str = None,
    parent_id: int = None,
    path: str = None,
    icon: str = None,
    sort_order: int = None,
    is_active: bool = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    permission = db.query(Permission).filter(Permission.id == perm_id).first()
    if not permission:
        raise HTTPException(status_code=404, detail="权限不存在")
    
    if name:
        permission.name = name
    if code:
        permission.code = code
    if type is not None:
        permission.type = type
    if parent_id is not None:
        permission.parent_id = parent_id
    if path is not None:
        permission.path = path
    if icon is not None:
        permission.icon = icon
    if sort_order is not None:
        permission.sort_order = sort_order
    if is_active is not None:
        permission.is_active = is_active
    
    db.commit()
    db.refresh(permission)
    return permission


@router.delete("/{perm_id}")
def delete_permission(
    perm_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    permission = db.query(Permission).filter(Permission.id == perm_id).first()
    if not permission:
        raise HTTPException(status_code=404, detail="权限不存在")
    
    children = db.query(Permission).filter(Permission.parent_id == perm_id).all()
    for child in children:
        child.parent_id = None
    
    db.delete(permission)
    db.commit()
    return {"message": "删除成功"}

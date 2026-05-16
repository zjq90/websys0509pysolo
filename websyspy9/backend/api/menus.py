from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from config.database import get_db
from models.models import MenuConfig
from schemas.schemas import MenuConfig as MenuSchema, MenuConfigCreate, MenuConfigUpdate
from config.deps import get_current_active_user

router = APIRouter(prefix="/menus")


@router.get("/", response_model=List[MenuSchema])
def get_menus(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    menus = db.query(MenuConfig).order_by(MenuConfig.sort_order).offset(skip).limit(limit).all()
    return menus


@router.get("/tree")
def get_menu_tree(
    position: str = None,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    query = db.query(MenuConfig).filter(MenuConfig.is_active == True, MenuConfig.is_visible == True)
    if position:
        query = query.filter(MenuConfig.position == position)
    
    all_menus = query.order_by(MenuConfig.sort_order).all()
    
    menu_dict = {}
    root_menus = []
    
    for menu in all_menus:
        menu_data = {
            "id": menu.id,
            "name": menu.name,
            "code": menu.code,
            "path": menu.path,
            "icon": menu.icon,
            "position": menu.position,
            "children": []
        }
        menu_dict[menu.id] = menu_data
        
        if menu.parent_id is None:
            root_menus.append(menu_data)
        else:
            if menu.parent_id in menu_dict:
                menu_dict[menu.parent_id]["children"].append(menu_data)
    
    return root_menus


@router.get("/{menu_id}", response_model=MenuSchema)
def get_menu(
    menu_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    menu = db.query(MenuConfig).filter(MenuConfig.id == menu_id).first()
    if not menu:
        raise HTTPException(status_code=404, detail="菜单不存在")
    return menu


@router.post("/", response_model=MenuSchema)
def create_menu(
    menu_in: MenuConfigCreate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    db_menu = db.query(MenuConfig).filter(MenuConfig.code == menu_in.code).first()
    if db_menu:
        raise HTTPException(status_code=400, detail="菜单编码已存在")
    
    menu = MenuConfig(**menu_in.model_dump())
    db.add(menu)
    db.commit()
    db.refresh(menu)
    return menu


@router.put("/{menu_id}", response_model=MenuSchema)
def update_menu(
    menu_id: int,
    menu_in: MenuConfigUpdate,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    menu = db.query(MenuConfig).filter(MenuConfig.id == menu_id).first()
    if not menu:
        raise HTTPException(status_code=404, detail="菜单不存在")
    
    update_data = menu_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(menu, field, value)
    
    db.commit()
    db.refresh(menu)
    return menu


@router.delete("/{menu_id}")
def delete_menu(
    menu_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(get_current_active_user)
):
    menu = db.query(MenuConfig).filter(MenuConfig.id == menu_id).first()
    if not menu:
        raise HTTPException(status_code=404, detail="菜单不存在")
    
    children = db.query(MenuConfig).filter(MenuConfig.parent_id == menu_id).all()
    for child in children:
        child.parent_id = None
    
    db.delete(menu)
    db.commit()
    return {"message": "删除成功"}

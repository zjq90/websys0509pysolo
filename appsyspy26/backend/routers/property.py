from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from typing import List, Optional
import shutil
import uuid
from datetime import datetime

from backend.database import get_db
from backend.models.property import Property, PropertyImage
from backend.schemas.property import (
    PropertyCreate, PropertyUpdate, PropertyResponse,
    PropertyImageCreate, PropertyImageResponse, PropertyGroupResponse
)
from backend.config import settings

router = APIRouter(prefix="/properties", tags=["房源管理"])


@router.post("", response_model=PropertyResponse, summary="添加房源")
def create_property(property_in: PropertyCreate, db: Session = Depends(get_db)):
    db_property = Property(**property_in.model_dump())
    db.add(db_property)
    db.commit()
    db.refresh(db_property)
    return db_property


@router.get("", response_model=List[PropertyResponse], summary="获取房源列表")
def get_properties(
    skip: int = 0,
    limit: int = 100,
    district: Optional[str] = None,
    house_type: Optional[str] = None,
    status: Optional[str] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Property)
    if district:
        query = query.filter(Property.district == district)
    if house_type:
        query = query.filter(Property.house_type == house_type)
    if status:
        query = query.filter(Property.status == status)
    properties = query.offset(skip).limit(limit).all()
    for p in properties:
        if p.district and p.house_type:
            p.group_name = f"{p.district}-{p.house_type}"
    return properties


@router.get("/groups", response_model=List[PropertyGroupResponse], summary="房源分组统计")
def get_property_groups(group_by: str = Query("district", description="district或house_type"), db: Session = Depends(get_db)):
    properties = db.query(Property).all()
    groups = {}
    for p in properties:
        if group_by == "district":
            key = p.district or "未分区"
        else:
            key = p.house_type or "未知户型"
        if key not in groups:
            groups[key] = {"group_name": key, "count": 0, "total_rent": 0}
        groups[key]["count"] += 1
        groups[key]["total_rent"] += p.rent_amount
    return list(groups.values())


@router.get("/{property_id}", response_model=PropertyResponse, summary="获取房源详情")
def get_property(property_id: int, db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="房源不存在")
    if db_property.district and db_property.house_type:
        db_property.group_name = f"{db_property.district}-{db_property.house_type}"
    return db_property


@router.put("/{property_id}", response_model=PropertyResponse, summary="更新房源信息")
def update_property(property_id: int, property_in: PropertyUpdate, db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="房源不存在")
    update_data = property_in.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_property, key, value)
    db.commit()
    db.refresh(db_property)
    return db_property


@router.delete("/{property_id}", summary="删除房源")
def delete_property(property_id: int, db: Session = Depends(get_db)):
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="房源不存在")
    db.delete(db_property)
    db.commit()
    return {"message": "删除成功"}


@router.post("/{property_id}/images", response_model=PropertyImageResponse, summary="上传房源图片")
def upload_property_image(
    property_id: int,
    image_type: str = "house",
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    db_property = db.query(Property).filter(Property.id == property_id).first()
    if not db_property:
        raise HTTPException(status_code=404, detail="房源不存在")
    
    file_ext = file.filename.split(".")[-1] if "." in file.filename else "jpg"
    file_name = f"{uuid.uuid4()}.{file_ext}"
    file_path = settings.UPLOAD_DIR / file_name
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    image_in = PropertyImageCreate(
        image_type=image_type,
        image_path=str(file_path),
        image_name=file.filename
    )
    db_image = PropertyImage(property_id=property_id, **image_in.model_dump())
    db.add(db_image)
    db.commit()
    db.refresh(db_image)
    return db_image


@router.get("/{property_id}/images", response_model=List[PropertyImageResponse], summary="获取房源图片列表")
def get_property_images(property_id: int, db: Session = Depends(get_db)):
    images = db.query(PropertyImage).filter(PropertyImage.property_id == property_id).all()
    return images


@router.delete("/{property_id}/images/{image_id}", summary="删除房源图片")
def delete_property_image(property_id: int, image_id: int, db: Session = Depends(get_db)):
    db_image = db.query(PropertyImage).filter(
        PropertyImage.id == image_id,
        PropertyImage.property_id == property_id
    ).first()
    if not db_image:
        raise HTTPException(status_code=404, detail="图片不存在")
    import os
    if os.path.exists(db_image.image_path):
        os.remove(db_image.image_path)
    db.delete(db_image)
    db.commit()
    return {"message": "删除成功"}

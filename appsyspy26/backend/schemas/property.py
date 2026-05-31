from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date


class PropertyImageBase(BaseModel):
    image_type: Optional[str] = "house"
    image_path: str
    image_name: Optional[str] = None


class PropertyImageCreate(PropertyImageBase):
    pass


class PropertyImageResponse(PropertyImageBase):
    id: int
    uploaded_at: datetime

    class Config:
        from_attributes = True


class PropertyBase(BaseModel):
    address: str = Field(..., max_length=255)
    house_type: str = Field(..., max_length=50)
    area: float = Field(..., gt=0)
    rent_amount: float = Field(..., gt=0)
    deposit: Optional[float] = 0
    payment_cycle: Optional[str] = "monthly"
    district: Optional[str] = None
    building: Optional[str] = None
    room_number: Optional[str] = None
    appliances: Optional[str] = None
    notes: Optional[str] = None
    status: Optional[str] = "vacant"


class PropertyCreate(PropertyBase):
    pass


class PropertyUpdate(PropertyBase):
    address: Optional[str] = None
    house_type: Optional[str] = None
    area: Optional[float] = None
    rent_amount: Optional[float] = None


class PropertyResponse(PropertyBase):
    id: int
    created_at: datetime
    updated_at: datetime
    images: List[PropertyImageResponse] = []
    group_name: Optional[str] = None

    class Config:
        from_attributes = True


class PropertyGroupResponse(BaseModel):
    group_name: str
    count: int
    total_rent: float

    class Config:
        from_attributes = True


class PropertyListResponse(BaseModel):
    total: int
    items: List[PropertyResponse]

    class Config:
        from_attributes = True

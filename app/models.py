from pydantic import BaseModel, Field
from typing import Optional
from bson import ObjectId
from datetime import datetime




class PyObjectId(ObjectId):
@classmethod
def __get_validators__(cls):
yield cls.validate


@classmethod
def validate(cls, v):
if not ObjectId.is_valid(v):
raise ValueError("Invalid objectid")
return ObjectId(v)




class ItemCreate(BaseModel):
name: str = Field(..., min_length=1)
description: Optional[str] = None
price: float = Field(..., gt=0)
quantity: int = Field(..., ge=0)




class ItemUpdate(BaseModel):
name: Optional[str]
description: Optional[str]
price: Optional[float]
quantity: Optional[int]




class ItemOut(BaseModel):
id: str
name: str
description: Optional[str]
price: float
quantity: int
created_at: Optional[datetime]


class Config:
orm_mode = True
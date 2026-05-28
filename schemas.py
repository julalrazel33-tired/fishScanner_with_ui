from pydantic import BaseModel
from datetime import datetime
from typing import Any, Optional

class ScanCreate(BaseModel):
    filename: str
    prediction: Any  # Allows Python dict mapping for your JSON field

class ScanUpdate(BaseModel):
    status: Optional[str] = None


class ScanBase(BaseModel):
    filename: str

class ScanCreate(ScanBase):
    prediction: Any

class ScanUpdate(BaseModel):
    status: Optional[str] = None

class ScanResponse(ScanBase):
    id: int
    prediction: Any
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
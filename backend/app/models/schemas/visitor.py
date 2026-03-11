from pydantic import BaseModel, Field, EmailStr
from typing import Optional


class VisitorCreateSchema(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    email: EmailStr
    phone: str = Field(..., min_length=1, max_length=20)
    company: str = Field(..., min_length=1, max_length=200)
    purpose: str = Field(..., pattern="^(meeting|interview|delivery|maintenance|other)$")
    host_name: str = Field(..., min_length=1, max_length=200)
    host_department: str = Field(..., min_length=1, max_length=200)
    expected_date: str = Field(..., min_length=1, max_length=10, description="YYYY-MM-DD")


class VisitorUpdateSchema(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=200)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, min_length=1, max_length=20)
    company: Optional[str] = Field(None, min_length=1, max_length=200)
    purpose: Optional[str] = Field(None, pattern="^(meeting|interview|delivery|maintenance|other)$")
    host_name: Optional[str] = Field(None, min_length=1, max_length=200)
    host_department: Optional[str] = Field(None, min_length=1, max_length=200)
    expected_date: Optional[str] = Field(None, min_length=1, max_length=10)
    status: Optional[str] = Field(None, pattern="^(pre_registered|checked_in|checked_out|cancelled)$")
    version: int


class VisitorListParams(BaseModel):
    page: int = Field(1, ge=1)
    limit: int = Field(10, ge=1, le=100)
    status: Optional[str] = None
    date: Optional[str] = None
    host: Optional[str] = None
    search: Optional[str] = None

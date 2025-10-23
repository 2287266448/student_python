from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime

class StudentBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100, description="Student's full name")
    email: EmailStr = Field(..., description="Student's email address")
    age: int = Field(..., ge=16, le=100, description="Student's age")
    major: str = Field(..., min_length=1, max_length=50, description="Student's major")
    gpa: Optional[float] = Field(None, ge=0.0, le=4.0, description="Student's GPA")

class StudentCreate(StudentBase):
    """Schema for creating a new student"""
    pass

class StudentUpdate(BaseModel):
    """Schema for updating a student"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, ge=16, le=100)
    major: Optional[str] = Field(None, min_length=1, max_length=50)
    gpa: Optional[float] = Field(None, ge=0.0, le=4.0)

class Student(StudentBase):
    """Schema for student response"""
    id: int = Field(..., description="Student's unique identifier")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    updated_at: datetime = Field(default_factory=datetime.now, description="Last update timestamp")

    class Config:
        from_attributes = True
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "张三",
                "email": "zhangsan@example.com",
                "age": 20,
                "major": "Computer Science",
                "gpa": 3.8,
                "created_at": "2023-01-01T00:00:00",
                "updated_at": "2023-01-01T00:00:00"
            }
        }
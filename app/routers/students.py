from fastapi import APIRouter, HTTPException, status
from typing import List, Optional
from app.schemas.student import Student, StudentCreate, StudentUpdate
from app.models.student import students_db

router = APIRouter()

@router.get("/students", response_model=List[Student])
async def get_students(skip: int = 0, limit: int = 100):
    """Get all students with pagination"""
    return list(students_db.values())[skip:skip + limit]

@router.get("/students/{student_id}", response_model=Student)
async def get_student(student_id: int):
    """Get a specific student by ID"""
    if student_id not in students_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    return students_db[student_id]

@router.post("/students", response_model=Student, status_code=status.HTTP_201_CREATED)
async def create_student(student: StudentCreate):
    """Create a new student"""
    # Generate new ID
    new_id = max(students_db.keys()) + 1 if students_db else 1
    
    # Check if email already exists
    for existing_student in students_db.values():
        if existing_student["email"] == student.email:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )
    
    new_student = Student(
        id=new_id,
        **student.dict()
    )
    students_db[new_id] = new_student.dict()
    return new_student

@router.put("/students/{student_id}", response_model=Student)
async def update_student(student_id: int, student_update: StudentUpdate):
    """Update a student"""
    if student_id not in students_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    # Check if email already exists (if being updated)
    if student_update.email:
        for sid, existing_student in students_db.items():
            if sid != student_id and existing_student["email"] == student_update.email:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail="Email already registered"
                )
    
    # Update student data
    student_data = students_db[student_id].copy()
    update_data = student_update.dict(exclude_unset=True)
    student_data.update(update_data)
    
    updated_student = Student(**student_data)
    students_db[student_id] = updated_student.dict()
    return updated_student

@router.delete("/students/{student_id}")
async def delete_student(student_id: int):
    """Delete a student"""
    if student_id not in students_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student not found"
        )
    
    deleted_student = students_db.pop(student_id)
    return {"message": f"Student {deleted_student['name']} deleted successfully"}

@router.get("/students/search/", response_model=List[Student])
async def search_students(
    name: Optional[str] = None,
    email: Optional[str] = None,
    major: Optional[str] = None
):
    """Search students by name, email, or major"""
    results = []
    
    for student in students_db.values():
        match = True
        
        if name and name.lower() not in student["name"].lower():
            match = False
        if email and email.lower() not in student["email"].lower():
            match = False
        if major and major.lower() not in student["major"].lower():
            match = False
            
        if match:
            results.append(Student(**student))
    
    return results
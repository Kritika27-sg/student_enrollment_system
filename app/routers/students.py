
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database.db import get_db
from app.models.models import Student
from app.auth import get_current_admin
from app.schemas.schemas import (
    StudentCreate, StudentUpdate,
    StudentResponse, StudentListResponse,
    MessageResponse
)

router = APIRouter(
    prefix="/students",
    tags=["👨‍🎓 Students"],
    dependencies=[Depends(get_current_admin)]
)


@router.post(
    "/",
    response_model=StudentResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new student",
)
def create_student(student_data: StudentCreate, db: Session = Depends(get_db)):
    existing = db.query(Student).filter(Student.email == student_data.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Student with email '{student_data.email}' already exists.",
        )
    new_student = Student(**student_data.model_dump())
    db.add(new_student)
    db.commit()
    db.refresh(new_student)
    return new_student


@router.get(
    "/",
    response_model=StudentListResponse,
    summary="Get all students",
)
def get_all_students(
    skip:      int            = Query(0, ge=0, description="Number of records to skip"),
    limit:     int            = Query(10, ge=1, le=100, description="Max records to return"),
    is_active: Optional[bool] = Query(None, description="Filter by active status"),
    db: Session = Depends(get_db),
):
    query = db.query(Student)
    if is_active is not None:
        query = query.filter(Student.is_active == is_active)
    total    = query.count()
    students = query.offset(skip).limit(limit).all()
    return {"total": total, "students": students}


@router.get(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Get a student by ID",
)
def get_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found.",
        )
    return student


@router.put(
    "/{student_id}",
    response_model=StudentResponse,
    summary="Update a student",
)
def update_student(student_id: int, update_data: StudentUpdate, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found.",
        )
    update_fields = update_data.model_dump(exclude_unset=True)
    if "email" in update_fields:
        email_conflict = db.query(Student).filter(
            Student.email == update_fields["email"],
            Student.id != student_id
        ).first()
        if email_conflict:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Email '{update_fields['email']}' is already taken.",
            )
    for field, value in update_fields.items():
        setattr(student, field, value)
    db.commit()
    db.refresh(student)
    return student


@router.delete(
    "/{student_id}",
    response_model=MessageResponse,
    summary="Delete a student",
)
def delete_student(student_id: int, db: Session = Depends(get_db)):
    student = db.query(Student).filter(Student.id == student_id).first()
    if not student:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Student with ID {student_id} not found.",
        )
    db.delete(student)
    db.commit()
    return {"message": "Student deleted successfully", "detail": f"Student '{student.name}' has been removed."}


from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import Optional

from app.database.db import get_db
from app.models.models import Course
from app.auth import get_current_admin
from app.schemas.schemas import (
    CourseCreate, CourseUpdate,
    CourseResponse, MessageResponse
)

router = APIRouter(
    prefix="/courses",
    tags=["📚 Courses"],
    dependencies=[Depends(get_current_admin)]
)


@router.post(
    "/",
    response_model=CourseResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new course",
)
def create_course(course_data: CourseCreate, db: Session = Depends(get_db)):
    new_course = Course(**course_data.model_dump())
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course


@router.get(
    "/",
    response_model=list[CourseResponse],
    summary="Get all courses",
)
def get_all_courses(
    skip:      int            = Query(0, ge=0),
    limit:     int            = Query(10, ge=1, le=100),
    is_active: Optional[bool] = Query(None),
    db: Session = Depends(get_db),
):
    query = db.query(Course)
    if is_active is not None:
        query = query.filter(Course.is_active == is_active)
    return query.offset(skip).limit(limit).all()


@router.get(
    "/{course_id}",
    response_model=CourseResponse,
    summary="Get a course by ID",
)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with ID {course_id} not found.",
        )
    return course


@router.put(
    "/{course_id}",
    response_model=CourseResponse,
    summary="Update a course",
)
def update_course(course_id: int, update_data: CourseUpdate, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with ID {course_id} not found.",
        )
    for field, value in update_data.model_dump(exclude_unset=True).items():
        setattr(course, field, value)
    db.commit()
    db.refresh(course)
    return course


@router.delete(
    "/{course_id}",
    response_model=MessageResponse,
    summary="Delete a course",
)
def delete_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == course_id).first()
    if not course:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Course with ID {course_id} not found.",
        )
    db.delete(course)
    db.commit()
    return {"message": "Course deleted successfully", "detail": f"'{course.title}' has been removed."}


from pydantic import BaseModel, EmailStr, Field
from typing import Optional, List
from datetime import datetime



class StudentBase(BaseModel):
    """Shared fields used in both create and update."""
    name:  str        = Field(..., min_length=2, max_length=100, example="Ravi Kumar")
    email: EmailStr   = Field(..., example="ravi@example.com")
    phone: Optional[str] = Field(None, max_length=20, example="+91-9876543210")
    bio:   Optional[str] = Field(None, max_length=500, example="Passionate about backend development")


class StudentCreate(StudentBase):
    """Schema for POST /students — creating a new student."""
    pass


class StudentUpdate(BaseModel):
    """Schema for PUT /students/{id} — all fields optional for partial update."""
    name:      Optional[str]   = Field(None, min_length=2, max_length=100)
    email:     Optional[EmailStr] = None
    phone:     Optional[str]   = None
    bio:       Optional[str]   = None
    is_active: Optional[bool]  = None


class StudentResponse(StudentBase):
    """Schema for responses — includes DB-generated fields."""
    id:        int
    is_active: bool
    created_at: Optional[datetime]

    class Config:
        from_attributes = True


class StudentListResponse(BaseModel):
    """Paginated list response for GET /students."""
    total:    int
    students: List[StudentResponse]



class CourseBase(BaseModel):
    title:        str           = Field(..., min_length=3, max_length=200, example="FastAPI for Beginners")
    description:  Optional[str] = Field(None, example="Learn REST APIs with FastAPI framework")
    instructor:   str           = Field(..., example="Priya Sharma")
    duration_hrs: Optional[int] = Field(0, ge=0, example=12)


class CourseCreate(CourseBase):
    """Schema for POST /courses."""
    pass


class CourseUpdate(BaseModel):
    """Schema for PUT /courses/{id}."""
    title:        Optional[str] = None
    description:  Optional[str] = None
    instructor:   Optional[str] = None
    duration_hrs: Optional[int] = Field(None, ge=0)
    is_active:    Optional[bool] = None


class CourseResponse(CourseBase):
    """Response schema for courses."""
    id:         int
    is_active:  bool
    created_at: Optional[datetime]

    class Config:
        from_attributes = True



class EnrollmentCreate(BaseModel):
    """Schema for POST /enrollments — enroll a student in a course."""
    student_id: int = Field(..., example=1)
    course_id:  int = Field(..., example=1)


class EnrollmentUpdate(BaseModel):
    """Schema for PUT /enrollments/{id} — update grade or completion."""
    grade:     Optional[str]  = Field(None, max_length=5, example="A+")
    completed: Optional[bool] = None


class EnrollmentResponse(BaseModel):
    """Response includes nested student and course info."""
    id:          int
    student_id:  int
    course_id:   int
    grade:       Optional[str]
    completed:   bool
    enrolled_at: Optional[datetime]
    student:     Optional[StudentResponse]
    course:      Optional[CourseResponse]

    class Config:
        from_attributes = True



class MessageResponse(BaseModel):
    """Generic success message response."""
    message: str
    detail:  Optional[str] = None

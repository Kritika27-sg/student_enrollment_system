
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey, DateTime, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database.db import Base


class Admin(Base):
    """
    🔐 Admin Table
    Only admins can access and manage the system.
    Passwords are stored as bcrypt hashes — never plain text.
    """
    __tablename__ = "admins"

    id         = Column(Integer, primary_key=True, index=True)
    username   = Column(String(50), unique=True, index=True, nullable=False)
    email      = Column(String(150), unique=True, index=True, nullable=False)
    password   = Column(String(255), nullable=False)
    is_active  = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    def __repr__(self):
        return f"<Admin id={self.id} username={self.username}>"


class Student(Base):
    """
    📋 Student Table
    Represents a junior developer in the mentorship program.
    """
    __tablename__ = "students"

    id        = Column(Integer, primary_key=True, index=True)
    name      = Column(String(100), nullable=False)
    email     = Column(String(150), unique=True, index=True, nullable=False)
    phone     = Column(String(20), nullable=True)
    bio       = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    enrollments = relationship("Enrollment", back_populates="student", cascade="all, delete")

    def __repr__(self):
        return f"<Student id={self.id} name={self.name}>"


class Course(Base):
    """
    📚 Course Table
    Represents a technical course available in the program.
    """
    __tablename__ = "courses"

    id          = Column(Integer, primary_key=True, index=True)
    title       = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    instructor  = Column(String(100), nullable=False)
    duration_hrs = Column(Integer, default=0)
    is_active   = Column(Boolean, default=True)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())
    updated_at  = Column(DateTime(timezone=True), onupdate=func.now())

    enrollments = relationship("Enrollment", back_populates="course", cascade="all, delete")

    def __repr__(self):
        return f"<Course id={self.id} title={self.title}>"


class Enrollment(Base):
    """
    🔗 Enrollment Table
    Junction table linking Students ↔ Courses (Many-to-Many).
    """
    __tablename__ = "enrollments"

    id         = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id  = Column(Integer, ForeignKey("courses.id"), nullable=False)
    grade      = Column(String(5), nullable=True)
    completed  = Column(Boolean, default=False)
    enrolled_at = Column(DateTime(timezone=True), server_default=func.now())

    student = relationship("Student", back_populates="enrollments")
    course  = relationship("Course", back_populates="enrollments")

    def __repr__(self):
        return f"<Enrollment student={self.student_id} course={self.course_id}>"

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Integer, String, Boolean, Column, ForeignKey, UniqueConstraint
from datetime import datetime

db = SQLAlchemy()



class Admin(db.Model):
    __tablename__ = 'admin'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)

class Student(db.Model):
    __tablename__ = 'student'
    id = db.Column(db.Integer, primary_key=True)
    # New User ID
    user_id = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)
    full_name = db.Column(db.String(100))
    roll_no = db.Column(db.String(20), unique=True)
    branch = db.Column(db.String(50))
    cgpa = db.Column(db.Float)
    passout_year = db.Column(db.Integer)
    resume = db.Column(db.String(264))
    phone = db.Column(db.String(15))
    linkedin = db.Column(db.String(255))
    github = db.Column(db.String(255))

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )
    is_active = db.Column(db.Boolean, default=True)
    status = db.Column(db.String(20), nullable=False, default='pending')
    applications = db.relationship(
        'Application',
        back_populates='student',
        cascade="all, delete-orphan"
    )


class Company(db.Model):
    __tablename__ = 'company'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(256), nullable=False)
    website = db.Column(db.String(120), unique=True)
    hr_name = db.Column(db.String(50))
    hr_contact = db.Column(db.String(15))
    desc = db.Column(db.String(300))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    is_approved = db.Column(db.Boolean, default=False)
    is_active = db.Column(db.Boolean, default=False)
    status = db.Column(db.String(20), nullable=False, default='pending')

    # Relationship: One company -> many placement drives
    drives = db.relationship(
        'PlacementDrive',
        back_populates='company',
        cascade="all, delete-orphan"
    )




class PlacementDrive(db.Model):
    __tablename__ = 'placement_drives'
    id = db.Column(db.Integer, primary_key=True)
    company_id = db.Column(
        db.Integer,
        db.ForeignKey('company.id'),
        nullable=False
    )
    drive_name=db.Column(db.String(24))
    job_title = db.Column(db.String(100), nullable=False)
    desc = db.Column(db.String(255))
    eligible_branches = db.Column(db.String(255))
    min_cgpa = db.Column(db.Float, default=0.0)
    salary = db.Column(db.Float, default=0.0)
    vacancies = db.Column(db.Integer)
    job_type = db.Column(db.String(30))
    location = db.Column(db.String(100))
    start_year = db.Column(db.Integer, nullable=False)
    end_year = db.Column(db.Integer, nullable=False)
    status = db.Column(db.String(20), default='pending')
    is_active = db.Column(db.Boolean, default=True)
    deadline = db.Column(db.DateTime)

    # Relationship: Drive belongs to a company
    company = db.relationship(
        'Company',
        back_populates='drives'
    )

    # Relationship: One drive -> many applications
    applications = db.relationship(
        'Application',
        back_populates='drive',
        cascade="all, delete-orphan"
    )




class Application(db.Model):
    __tablename__ = 'applications'
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer,db.ForeignKey('student.id'),nullable=False)
    drive_id = db.Column(db.Integer,db.ForeignKey('placement_drives.id'),nullable=False)
    applied_on = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(20),default='Applied')
    remark = db.Column(db.String(255))

    # Interview Details
    interview_date = db.Column(db.DateTime)
    interview_mode = db.Column(db.String(30))
    # Online / Offline
    interview_location = db.Column(db.String(255))
    updated_on = db.Column(
    db.DateTime,
    default=datetime.utcnow,
    onupdate=datetime.utcnow
)

    # Prevent duplicate applications
    __table_args__ = (
        UniqueConstraint(
            'student_id',
            'drive_id',
            name='unique_application'
        ),
    )

    # Relationship: application belongs to student
    student = db.relationship(
        'Student',
        back_populates='applications'
    )

    # Relationship: application belongs to drive
    drive = db.relationship(
        'PlacementDrive',
        back_populates='applications'
    )
from flask import request, current_app as app
from flask_restful import Resource, Api
from models import db, Admin, Company, Student, Application, PlacementDrive
from flask_jwt_extended import get_jwt_identity, create_access_token, jwt_required
from datetime import datetime



class PlacementDriveListAPI(Resource):
    @jwt_required()
    def get(self):
        drives = PlacementDrive.query.all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "job_title": drive.job_title,
                "company": drive.company.name,
                "location": drive.location,
                "salary": drive.salary,
                "deadline": drive.deadline.isoformat() if drive.deadline else None,
                "status": drive.status
            })
        return result, 200
    


class PlacementDriveDetailsAPI(Resource):

    @jwt_required()
    def get(self, drive_id):

        student_id = get_jwt_identity()

        drive = PlacementDrive.query.get(drive_id)

        if not drive:
            return {
                "message": "Placement Drive not found"
            }, 404

        application = Application.query.filter_by(
            student_id=student_id,
            drive_id=drive.id
        ).first()

        return {

            "id": drive.id,

            "drive_name": drive.drive_name,

            "job_title": drive.job_title,

            "description": drive.desc,

            "company": drive.company.name,

            "eligible_branches": drive.eligible_branches,

            "min_cgpa": drive.min_cgpa,

            "salary": drive.salary,

            "vacancies": drive.vacancies,

            "job_type": drive.job_type,

            "location": drive.location,

            "start_year": drive.start_year,

            "end_year": drive.end_year,

            "deadline": drive.deadline.isoformat()
            if drive.deadline else None,

            "status": drive.status,

            "already_applied": application is not None

        }, 200
    


class ActivePlacementDriveAPI(Resource):
    @jwt_required()
    def get(self):
        drives = PlacementDrive.query.filter_by(
            status="approved",
            is_active=True
        ).all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "company": drive.company.name,
                "job_title": drive.job_title,
                "location": drive.location,
                "deadline": drive.deadline.isoformat() if drive.deadline else None
            })

        return result, 200

class UpcomingDriveAPI(Resource):
    @jwt_required()
    def get(self):
        today = datetime.utcnow()
        drives = PlacementDrive.query.filter(
            PlacementDrive.deadline >= today
        ).all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "company": drive.company.name,
                "deadline": drive.deadline.isoformat() if drive.deadline else None
            })
        return result, 200



class SearchPlacementDriveAPI(Resource):
    @jwt_required()
    def get(self):
        keyword = request.args.get("keyword", "")
        drives = PlacementDrive.query.filter(
            PlacementDrive.drive_name.ilike(f"%{keyword}%")
        ).all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "company": drive.company.name,
                "job_title": drive.job_title
            })

        return result, 200
    

class FilterPlacementDriveAPI(Resource):
    @jwt_required()
    def get(self):
        location = request.args.get("location")
        job_type = request.args.get("job_type")
        query = PlacementDrive.query
        if location:
            query = query.filter_by(location=location)
        if job_type:
            query = query.filter_by(job_type=job_type)
        drives = query.all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "company": drive.company.name,
                "location": drive.location,
                "job_type": drive.job_type
            })
        return result, 200


class ApplyDriveAPI(Resource):
    @jwt_required()
    def post(self, drive_id):
        student_id = get_jwt_identity()
        student = Student.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404

        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            return {"message": "Placement Drive not found"}, 404

        if drive.status != "approved" or not drive.is_active:
            return {"message": "This placement drive is not active"}, 400

        # Eligibility checks
        if student.cgpa < drive.min_cgpa:
            return {"message": "Not eligible: CGPA criteria not met"}, 400

        branches = [b.strip() for b in drive.eligible_branches.split(",")]
        if student.branch not in branches:
            return {"message": "Not eligible: Branch criteria not met"}, 400

        if student.passout_year < drive.start_year or student.passout_year > drive.end_year:
            return {"message": "Not eligible: Passout year criteria not met"}, 400

        # Check for existing application
        existing_application = Application.query.filter_by(
            student_id=student.id, drive_id=drive.id
        ).first()

        if existing_application:
            return {"message": "You have already applied for this drive"}, 400

        new_application = Application(
            student_id=student.id,
            drive_id=drive.id,
            status="Applied",
            remark="Successfully applied"
        )

        db.session.add(new_application)
        db.session.commit()
        return {"message": "Successfully applied to the placement drive"}, 201

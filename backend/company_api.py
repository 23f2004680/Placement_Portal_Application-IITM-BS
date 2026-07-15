from flask import request, current_app as app
from flask_restful import Resource, Api
from models import db, Admin, Company, Student, Application, PlacementDrive
from flask_jwt_extended import get_jwt_identity, create_access_token, jwt_required
from datetime import datetime



class CompanyDashboardAPI(Resource):
    @jwt_required()
    def get(self):
        company_id = get_jwt_identity()
        company = Company.query.get(company_id)
        if not company:
            return {
                "message": "Company not found"
            }, 404

        drives = PlacementDrive.query.filter_by(
            company_id=company.id
        ).all()

        total_drives = len(drives)
        total_applications = 0
        drive_list = []
        for drive in drives:
            applicant_count = Application.query.filter_by(drive_id=drive.id).count()
            total_applications += applicant_count
            drive_list.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "job_title": drive.job_title,
                "location": drive.location,
                "salary": drive.salary,
                "vacancies": drive.vacancies,
                "deadline": drive.deadline.isoformat() if drive.deadline else None,
                "status": drive.status,
                "applications": applicant_count
            })

        return {
            "company": {
                "id": company.id,
                "name": company.name,
                "email": company.email,
                "website": company.website,
                "hr_name": company.hr_name,
                "hr_contact": company.hr_contact,
                "description": company.desc,
                "status": company.status
            },
            "statistics": {
                "total_drives": total_drives,
                "total_applications": total_applications
            },
            "drives": drive_list
        }, 200



class CreateDriveAPI(Resource):
    @jwt_required()
    def post(self):
        company_id = get_jwt_identity()
        company = Company.query.get(company_id)
        if not company:
            return {"message": "Company not found"}, 404
        data = request.get_json()
        print("Incoming Data:", data)
        print("Salary:", data.get("salary"))
        required = [
            "drive_name",
            "job_title",
            "eligible_branches",
            "salary",
            "vacancies",
            "location",
            "start_year",
            "end_year",
            "deadline"
        ]

        for field in required:
            if not data.get(field):
                return {
            "message": f"{field} is required."
        }, 400
        deadline_str = data.get("deadline")

        if not deadline_str:
            return {
                    "message": "Deadline is required."
                }, 400

        try:
            deadline = datetime.fromisoformat(deadline_str)
        except ValueError:
                return {
                    "message": "Invalid deadline format."
                }, 400

        if deadline <= datetime.now():
            return {
                    "message": "Deadline must be in the future."
                }, 400
        if data["start_year"] > data["end_year"]:
            return {
                "message": "Start year cannot be greater than end year."
            }, 400
        existing_drive = PlacementDrive.query.filter_by(
        company_id=company.id,
        drive_name=data["drive_name"].strip(),
        job_title=data["job_title"].strip(),
        location=data.get("location").strip()
        ).first()

        if existing_drive:
            return {
        "message": "A drive with the same name and job title already exists."
            }, 400
        
        drive = PlacementDrive(
            company_id=company.id,
            drive_name=data.get("drive_name"),
            job_title=data.get("job_title"),
            desc=data.get("desc"),
            eligible_branches=data.get("eligible_branches"),
            min_cgpa=data.get("min_cgpa"),
            salary=data.get("salary"),
            vacancies=data.get("vacancies"),
            job_type=data.get("job_type"),
            location=data.get("location"),
            start_year=data.get("start_year"),
            end_year=data.get("end_year"),
            deadline=deadline,
            status="pending",
            is_active=False
        )

        db.session.add(drive)
        db.session.commit()

        return {
            "message": "Placement Drive Created Successfully"
        }, 201

    
class CompanyCompleteDriveAPI(Resource):

    @jwt_required()
    def put(self, drive_id):

        company_id = get_jwt_identity()

        drive = PlacementDrive.query.filter_by(
            id=drive_id,
            company_id=company_id
        ).first()

        if not drive:
            return {
                "message": "Drive not found"
            }, 404

        drive.status = "completed"
        drive.is_active = False

        db.session.commit()

        return {
            "message": "Drive marked as completed successfully."
        }, 200

class CompanyDrivesAPI(Resource):
    @jwt_required()
    def get(self):
        company_id = get_jwt_identity()
        drives = PlacementDrive.query.filter_by(
            company_id=company_id
        ).all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "job_title": drive.job_title,
                "salary": drive.salary,
                "location": drive.location,
                "deadline": drive.deadline.isoformat() if drive.deadline else None,
                "status": drive.status,
                "applications": Application.query.filter_by(
                drive_id=drive.id
                ).count()
            })
        return result, 200


class CompanyApplicationsAPI(Resource):
    @jwt_required()
    def get(self):
        company_id = get_jwt_identity()
        drives = PlacementDrive.query.filter_by(company_id=company_id).all()
        drive_ids = [drive.id for drive in drives]
        applications = Application.query.filter(Application.drive_id.in_(drive_ids)).all()
        result = []
        for application in applications:
            result.append({
            "application_id": application.id,
            "drive_id": application.drive.id,
            "student_name": application.student.full_name,
            "roll_no": application.student.roll_no,
            "branch": application.student.branch,
            "cgpa": application.student.cgpa,
            "drive_name": application.drive.drive_name,
            "job_title": application.drive.job_title,
            "status": application.status,
            "remark": application.remark,
            "interview_date":
                application.interview_date.isoformat()
                if application.interview_date else None,
            "interview_mode": application.interview_mode,
            "interview_location": application.interview_location,
            "applied_on":
                application.applied_on.isoformat()
                if application.applied_on else None

})

        return result, 200


class UpdateApplicationStatusAPI(Resource):

    @jwt_required()
    def put(self, application_id):
        company_id = get_jwt_identity()
        application = Application.query.get(application_id)
        if not application:
            return {"message": "Application not found"}, 404

        if application.drive.company_id != int(company_id):
            return {"message": "Unauthorized to modify this application"}, 403
        data = request.get_json()
        new_status = data.get("status")

        if not new_status:
            return {"message": "Status is required"}, 400

        application.status = new_status
        db.session.commit()

        return {"message": "Application status updated successfully"}, 200


class ScheduleInterviewAPI(Resource):
    @jwt_required()
    def put(self, application_id):
        company_id = get_jwt_identity()
        application = Application.query.get(application_id)
        if not application:
            return {
                "message": "Application not found"
            }, 404

        # Verifying ownership
        if application.drive.company_id != int(company_id):
            return {
                "message": "Unauthorized"
            }, 403

        data = request.get_json()
        interview_date = data.get("interview_date")
        interview_mode = data.get("interview_mode")
        interview_location = data.get("interview_location")

        if not interview_date:
            return {
                "message": "Interview date is required"
            }, 400

        try:
            interview_date = datetime.fromisoformat(interview_date)
        except ValueError:
            return {
                "message": "Invalid datetime format"
            }, 400

        application.interview_date = interview_date
        application.interview_mode = interview_mode
        application.interview_location = interview_location
        application.status = "Interview Scheduled"
        db.session.commit()
        return {
            "message": "Interview scheduled successfully"
        }, 200
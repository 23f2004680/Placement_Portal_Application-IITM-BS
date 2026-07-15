from flask import request, current_app as app
from flask_restful import Resource, Api
from models import db, Application
from flask_jwt_extended import get_jwt_identity, jwt_required




class ApplicationListAPI(Resource):

    @jwt_required()
    def get(self):
        applications = Application.query.all()
        result = []
        for application in applications:
            result.append({
                "application_id": application.id,
                "student_name": application.student.full_name,
                "roll_no": application.student.roll_no,
                "company_name": application.drive.company.name,
                "drive_name": application.drive.drive_name,
                "job_title": application.drive.job_title,
                "resume": application.student.resume,
                "status": application.status,
                "applied_on": application.applied_on.isoformat() if application.applied_on else None,
            })

        return result, 200
    

class ApplicationDetailsAPI(Resource):
    @jwt_required()
    def get(self, application_id):
        application = Application.query.get(application_id)
        if not application:
            return {
                "message": "Application not found"
            }, 404
        return {
            "application_id": application.id,
            "student_name": application.student.full_name,
            "roll_no": application.student.roll_no,
            "email": application.student.email,
            "branch": application.student.branch,
            "cgpa": application.student.cgpa,
            "company": application.drive.company.name,
            "drive_name": application.drive.drive_name,
            "job_title": application.drive.job_title,
            "status": application.status,
            "remark": application.remark,
            "applied_on": application.applied_on.isoformat() if application.applied_on else None

        }, 200
    




class MyApplicationsAPI(Resource):
    @jwt_required()
    def get(self):
        student_id = get_jwt_identity()
        applications = Application.query.filter_by(
            student_id=student_id
        ).all()
        result = []
        for application in applications:
            result.append({
            "application_id": application.id,
            "drive_id": application.drive.id,
                "company": application.drive.company.name,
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
    

class DeleteApplicationAPI(Resource):
    @jwt_required()
    def delete(self, application_id):
        application = Application.query.get(application_id)
        if not application:
            return {
                "message": "Application not found"
            }, 404
        db.session.delete(application)
        db.session.commit()
        return {
            "message": "Application deleted successfully"
        }, 200
    

    
from flask import request
from flask_restful import Resource
from flask_jwt_extended import jwt_required
from datetime import datetime
from models import db, Student, Company, PlacementDrive, Application


class AdminDashboardAPI(Resource):

    @jwt_required()
    def get(self):

        total_students = Student.query.count()
        total_companies = Company.query.count()
        total_drives = PlacementDrive.query.count()
        total_applications = Application.query.count()

        return {
            "students": total_students,
            "companies": total_companies,
            "drives": total_drives,
            "applications": total_applications
        }, 200
    

class AdminCompanyListAPI(Resource):
    @jwt_required()
    def get(self):
        companies = Company.query.filter_by(is_approved=True).all()
        company_list = []
        for company in companies:
            company_list.append({
                "id": company.id,
                "name": company.name,
                "email": company.email,
                "website": company.website,
                "status": company.status,
                "approved": company.is_approved,
                "active": company.is_active
            })
        return company_list, 200
    


class ApproveCompanyAPI(Resource):
    @jwt_required()
    def put(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            return {"message": "Company not found"}, 404
        company.is_approved = True
        company.status = "approved"
        company.is_active = True
        db.session.commit()
        return {
            "message": "Company approved successfully"
        }, 200
    

class RejectCompanyAPI(Resource):
    @jwt_required()
    def put(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            return {
                "message": "Company not found"
            }, 404

        # Company registration rejected
        company.is_approved = False
        company.is_active = False
        company.status = "rejected"

        db.session.commit()

        return {
            "message": "Company registration rejected successfully"
        }, 200    
    
class BlockCompanyAPI(Resource):
    @jwt_required()
    def put(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            return {"message": "Company not found"}, 404

        company.is_active = False
        company.status = "blacklisted"
        db.session.commit()
        return {
            "message": "Company blocked successfully"
        }, 200
    


class StudentListAPI(Resource):
    @jwt_required()
    def get(self):
        students = Student.query.all()
        data = []
        for student in students:
            data.append({
                "id": student.id,
                "user_id": student.user_id,
                "roll_no": student.roll_no,
                "name": student.full_name,
                "email": student.email,
                "branch": student.branch,
                "cgpa": student.cgpa,
                "status": student.status
            })
        return data, 200


class RestoreCompanyAPI(Resource):
    @jwt_required()
    def put(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            return {"message": "Company not found"}, 404

        company.is_active = True
        company.status = "approved"
        company.is_approved = True
        db.session.commit()
        return {
            "message": "Company restored successfully"
        }, 200



class BlockStudentAPI(Resource):
    @jwt_required()
    def put(self, student_id):
        student = Student.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404
        student.is_active = False
        student.status = "blacklisted"
        db.session.commit()
        return {
            "message": "Student blocked successfully"
        }, 200
    

class RestoreStudentAPI(Resource):
    @jwt_required()
    def put(self, student_id):
        student = Student.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404
        student.is_active = True
        student.status = "approved"
        db.session.commit()
        return {
            "message": "Student restored successfully"
        }, 200


class ApproveDriveAPI(Resource):
    @jwt_required()
    def put(self, drive_id):
        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            return {"message": "Placement Drive not found"}, 404
        drive.is_active = True
        drive.status = "approved"
        db.session.commit()
        return {
            "message": "Placement Drive approved successfully"
        }, 200


class RejectDriveAPI(Resource):
    @jwt_required()
    def put(self, drive_id):
        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            return {"message": "Placement Drive not found"}, 404
        drive.is_active = False
        drive.status = "rejected"
        db.session.commit()
        return {
            "message": "Placement Drive rejected successfully"
        }, 200


class SearchCompanyAPI(Resource):
    @jwt_required()
    def get(self):
        keyword = request.args.get("keyword", "")
        companies = Company.query.filter(
            (Company.name.ilike(f"%{keyword}%")) |
            (Company.email.ilike(f"%{keyword}%"))
        ).all()

        company_list = []
        for company in companies:
            company_list.append({
                "id": company.id,
                "name": company.name,
                "email": company.email,
                "website": company.website,
                "status": company.status,
                "approved": company.is_approved,
                "active": company.is_active
            })

        return company_list, 200


class SearchStudentAPI(Resource):
    @jwt_required()
    def get(self):
        keyword = request.args.get("keyword", "")
        students = Student.query.filter(
            (Student.full_name.ilike(f"%{keyword}%")) |
            (Student.email.ilike(f"%{keyword}%")) |
            (Student.roll_no.ilike(f"%{keyword}%"))
        ).all()

        data = []
        for student in students:
            data.append({
                "id": student.id,
                "user_id": student.user_id,
                "roll_no": student.roll_no,
                "name": student.full_name,
                "email": student.email,
                "branch": student.branch,
                "cgpa": student.cgpa,
                "status": student.status
            })

        return data, 200



class PendingCompanyListAPI(Resource):

    @jwt_required()
    def get(self):

        companies = Company.query.filter(
            Company.status == "pending"
        ).all()

        result = []

        for company in companies:

            result.append({

                "id": company.id,
                "name": company.name,
                "email": company.email,
                "website": company.website,
                "hr_name": company.hr_name,
                "status": company.status

            })

        return result, 200

class AdminDriveListAPI(Resource):
    @jwt_required()
    def get(self):
        drives = PlacementDrive.query.all()
        result = []
        for drive in drives:
            result.append({
                "id": drive.id,
                "company": drive.company.name,
                "drive_name": drive.drive_name,
                "job_title": drive.job_title,
                "job_description": drive.desc,
    "location": drive.location,
                "deadline": drive.deadline.strftime("%d-%m-%Y")
                if drive.deadline else "",
                "status": drive.status,
                "is_active": drive.is_active
            })
        return result, 200
    

class CompleteDriveAPI(Resource):
    @jwt_required()
    def put(self, drive_id):
        drive = PlacementDrive.query.get(drive_id)
        if not drive:
            return {
                "message":"Drive not found"
            },404

        drive.is_active=False
        drive.status="completed"
        db.session.commit()
        return {
            "message":"Drive marked as completed"
        },200
    

class AdminApplicationListAPI(Resource):
    @jwt_required()
    def get(self):
        applications = Application.query.all()
        result=[]
        for app in applications:
            result.append({
                "id":app.id,
                "student":app.student.full_name,
                "company":app.drive.company.name,
                "drive":app.drive.drive_name,
                "date":app.applied_on.strftime("%d-%m-%Y"),
                "status":app.status
            })

        return result,200


class PlacementStatisticsAPI(Resource):

    @jwt_required()
    def get(self):

        total_students = Student.query.count()

        total_companies = Company.query.count()

        total_drives = PlacementDrive.query.count()

        total_applications = Application.query.count()

        selected_students = Application.query.filter_by(
            status="Selected"
        ).count()

        shortlisted_students = Application.query.filter_by(
            status="Shortlisted"
        ).count()

        rejected_students = Application.query.filter_by(
            status="Rejected"
        ).count()

        placement_percentage = 0

        if total_students > 0:

            placement_percentage = round(

                (selected_students / total_students) * 100,

                2

            )

        return {

            "total_students": total_students,

            "total_companies": total_companies,

            "total_drives": total_drives,

            "total_applications": total_applications,

            "selected_students": selected_students,

            "shortlisted_students": shortlisted_students,

            "rejected_students": rejected_students,

            "placement_percentage": placement_percentage

        }, 200
    

class PlacementReportAPI(Resource):

    @jwt_required()
    def get(self):

        reports = []

        applications = Application.query.all()

        for application in applications:

            reports.append({

                "student": application.student.full_name,

                "roll_no": application.student.roll_no,

                "company": application.drive.company.name,

                "drive": application.drive.drive_name,

                "job_title": application.drive.job_title,

                "status": application.status,

                "applied_on": application.applied_on.strftime("%d-%m-%Y")

            })

        return reports, 200
import os
from werkzeug.utils import secure_filename
from flask import request, current_app as app
from flask_restful import Resource, Api
from models import db, Admin, Company, Student, Application, PlacementDrive
from flask_jwt_extended import get_jwt_identity, create_access_token, jwt_required




class StudentDashboardAPI(Resource):
    @jwt_required()
    def get(self):
        student_id = get_jwt_identity()
        student = Student.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404
        applied = Application.query.filter_by(student_id=student.id).count()
        available = PlacementDrive.query.filter_by(
            status="approved",
            is_active=True
        ).count()
        return {
            "name": student.full_name,
            "branch": student.branch,
            "cgpa": student.cgpa,
            "applications": applied,
            "available_drives": available
        }, 200
    
    
class StudentDriveListAPI(Resource):
    @jwt_required()
    def get(self):
        student_id = get_jwt_identity()
        student = Student.query.get(student_id)
        if not student:
            return {"message": "Student not found"}, 404
        drives = PlacementDrive.query.filter_by(
            status="approved",
            is_active=True
        ).all()
        drive_list = []
        for drive in drives:
            # Eligibility Check
            if student.cgpa < drive.min_cgpa:
                continue
            branches = [b.strip() for b in drive.eligible_branches.split(",")]
            if student.branch not in branches:
                 continue
            if student.passout_year < drive.start_year:
                continue
            if student.passout_year > drive.end_year:
                continue
            company = Company.query.get(drive.company_id)
            drive_list.append({
    "drive_id": drive.id,
    "drive_name": drive.drive_name,
    "company": drive.company.name,
    "job_title": drive.job_title,
    "salary": drive.salary,
    "location": drive.location,
    "deadline": drive.deadline.strftime("%d-%m-%Y"),
    "vacancies": drive.vacancies,
    "job_type": drive.job_type,
})

        return drive_list, 200

    

class StudentCompanyDetailsAPI(Resource):
    @jwt_required()
    def get(self, company_id):
        company = Company.query.get(company_id)
        if not company:
            return {"message": "Company not found"}, 404

        drives = PlacementDrive.query.filter_by(
            company_id=company.id,
            status="approved",
            is_active=True
        ).all()

        drive_list = []
        for drive in drives:
            drive_list.append({
                "id": drive.id,
                "drive_name": drive.drive_name,
                "job_title": drive.job_title,
                "salary": drive.salary,
                "location": drive.location,
                "deadline": drive.deadline.isoformat() if drive.deadline else None
            })

        return {
            "company": {
                "id": company.id,
                "name": company.name,
                "website": company.website,
                "description": company.desc,
                "hr_name": company.hr_name,
                "hr_contact": company.hr_contact
            },
            "drives": drive_list
        }, 200
    

    
class StudentUpdateProfileAPI(Resource):
    @jwt_required()
    def put(self):
        student_id = get_jwt_identity()
        student = Student.query.get(student_id)

        if not student:
            return {"message": "Student not found"}, 404

        data = request.get_json()

        student.phone = data.get("phone", student.phone)
        student.linkedin = data.get("linkedin", student.linkedin)
        student.github = data.get("github", student.github)

        # Validate phone number
        if student.phone:
            if not student.phone.isdigit() or len(student.phone) != 10:
                return {
                    "message": "Invalid phone number. Phone number must contain exactly 10 digits."
                }, 400

        db.session.commit()

        return {
            "message": "Profile updated successfully"
        }, 200

class UploadResumeAPI(Resource):
    @jwt_required()
    def post(self):
        student_id = get_jwt_identity()
        student = Student.query.get(student_id)

        if not student:
            return {"message": "Student not found"}, 404

        if 'resume' not in request.files:
            return {"message": "No file provided"}, 400

        file = request.files['resume']

        if file.filename == '':
            return {"message": "No file selected"}, 400

        if file and file.filename.endswith('.pdf'):
            filename = secure_filename(f"resume_{student.id}_{file.filename}")
            
            upload_folder = os.path.join(app.root_path, 'static', 'resumes')
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)
                
            filepath = os.path.join(upload_folder, filename)
            file.save(filepath)

            # Save relative path in DB
            student.resume = f"static/resumes/{filename}"
            db.session.commit()

            return {"message": "Resume uploaded successfully"}, 200
        
        return {"message": "Invalid file format. Only PDF allowed."}, 400

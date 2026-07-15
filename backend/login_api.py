from flask import request, current_app as app
from flask_restful import Resource, Api
from models import db, Admin, Company, Student
from flask_jwt_extended import (get_jwt_identity,create_access_token,jwt_required)
from werkzeug.security import (generate_password_hash,check_password_hash)
from datetime import datetime


class LoginAPI(Resource):

    def post(self):

        data = request.get_json()

        if not (data.get("email") and data.get("password")):
            return {
                "message": "Both email and password are required!"
            }, 400

        email = data.get("email")
        password = data.get("password")

        # Search Admin
        user = Admin.query.filter_by(email=email).first()

        # Search Company
        if not user:
            user = Company.query.filter_by(email=email).first()

        # Search Student
        if not user:
            user = Student.query.filter_by(email=email).first()

        if not user:
            return {
                "message": "User not found!"
            }, 404

        # Check password
        if not check_password_hash(user.password, password):
            return {
                "message": "Incorrect password"
            }, 400

        # Determine role
        if isinstance(user, Admin):

            role = "admin"
            status = "approved"

        elif isinstance(user, Company):

            role = "company"
            status = user.status

            if user.status == "rejected":
                return {
                    "message": "Company registration rejected by Admin."
                }, 403

            if not user.is_approved:
                return {
                    "message": "Company approval pending!"
                }, 403

            if not user.is_active:
                return {
                    "message": "Company account is blocked!"
                }, 403

        else:

            role = "student"
            status = user.status

            if not user.is_active:
                return {
                    "message": "Student account is blocked!"
                }, 403

        token = create_access_token(identity=str(user.id))

        return {

            "message": "User Logged In",

            "token": token,

            "role": role,

            "status": status

        }, 200 

class StudentSignupAPI(Resource):
    def post(self):
        data = request.get_json()
        required = [
            "user_id",
            "full_name",
            "roll_no",
            "branch",
            "cgpa",
            "passout_year",
            "email",
            "password"
        ]
        for field in required:
            if not data.get(field):
                return {
                    "message": f"{field} is required."
                }, 400
                # CGPA validation
        try:
            cgpa = float(data["cgpa"])
        except (TypeError, ValueError):
            return {
                "message": "CGPA must be a number."
            }, 400

        if cgpa < 0 or cgpa > 10:
            return {
                "message": "CGPA must be between 0 and 10."
            }, 400

        # Passout year validation
        current_year = datetime.now().year

        if int(data["passout_year"]) < 2020 or int(data["passout_year"]) > current_year + 10:
            return {
                "message": "Invalid passout year."
            }, 400
        if Student.query.filter_by(email=data["email"]).first():
            return {"message": "Email already exists!"}, 400
        if Student.query.filter_by(user_id=data["user_id"]).first():
            return {"message": "User ID already exists!"}, 400
        if Student.query.filter_by(roll_no=data["roll_no"]).first():
            return {"message": "Roll Number already exists!"}, 400

        student = Student(
        user_id=data["user_id"],
        email=data["email"],
        password=generate_password_hash(data["password"]),
        full_name=data["full_name"],
        roll_no=data["roll_no"],
        branch=data["branch"],
        cgpa=data["cgpa"],
        passout_year=data["passout_year"],

        # Student accounts are active immediately
        status="approved",
        is_active=True
)
        db.session.add(student)
        db.session.commit()
        return {
            "message": "Student Registered Successfully"
        }, 201




class CompanySignupAPI(Resource):
    def post(self):
        data = request.get_json()
        required = [
            "name",
            "email",
            "password",
            "website",
            "hr_name",
            "hr_contact",
            "desc"
        ]

        for field in required:
            if not data.get(field):
                return {
                    "message": f"{field} is required."
                }, 400

        if len(data["name"].strip()) < 2:
            return {
        "message": "Company name is too short."
    }, 400

        if len(data["hr_name"].strip()) < 2:
            return {
                "message": "HR name is invalid."
            }, 400

        phone = data["hr_contact"]

        if not phone.isdigit() or len(phone) != 10:
            return {
                "message": "Invalid HR contact number."
            }, 400

        if Company.query.filter_by(email=data["email"]).first():
            return {"message": "Email already exists!"}, 400

        if Company.query.filter_by(name=data["name"]).first():
            return {"message": "Company already exists!"}, 400

        company = Company(
            name=data["name"],
            email=data["email"],
            password=generate_password_hash(data["password"]),
            website=data["website"],
            hr_name=data["hr_name"],
            hr_contact=data["hr_contact"],
            desc=data["desc"]
        )

        db.session.add(company)
        db.session.commit()

        return {
            "message": "Company Registered Successfully. Wait for Admin Approval."
        }, 201
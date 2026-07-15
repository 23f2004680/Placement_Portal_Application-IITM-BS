from flask import Flask,request
from flask_restful import Resource,Api
#import redis
import os
import time 
from admin_api import AdminApplicationListAPI, AdminCompanyListAPI, AdminDashboardAPI, AdminDriveListAPI, ApproveCompanyAPI, BlockCompanyAPI, BlockStudentAPI, CompleteDriveAPI, PlacementReportAPI, RestoreStudentAPI, StudentListAPI, RestoreCompanyAPI, ApproveDriveAPI, RejectDriveAPI, SearchCompanyAPI, SearchStudentAPI, PendingCompanyListAPI, RejectCompanyAPI
from models import Admin, db, Company, Student, Application, PlacementDrive
from admin_api import PlacementStatisticsAPI, PlacementReportAPI
from datetime import timedelta
from flask_jwt_extended import JWTManager
from werkzeug.security import generate_password_hash
# from worker import celery
# from worker import celery_init_app, celery_app
from flask_cors import CORS
from login_api import CompanySignupAPI, LoginAPI, StudentSignupAPI
from application_api import ApplicationListAPI, ApplicationDetailsAPI, DeleteApplicationAPI, MyApplicationsAPI
from student_api import StudentDashboardAPI, StudentCompanyDetailsAPI, StudentDriveListAPI, StudentUpdateProfileAPI, UploadResumeAPI
from company_api import (CompanyDashboardAPI,CompanyDrivesAPI,CreateDriveAPI,CompanyApplicationsAPI,UpdateApplicationStatusAPI,ScheduleInterviewAPI,CompanyCompleteDriveAPI)
from placementdrive_api import ActivePlacementDriveAPI, ApplyDriveAPI, FilterPlacementDriveAPI, PlacementDriveDetailsAPI, PlacementDriveListAPI, SearchPlacementDriveAPI, UpcomingDriveAPI



base_dir=os.path.abspath(os.path.dirname(__file__))

app=Flask(__name__)
CORS(
    app,
    resources={r"/*": {"origins": "http://localhost:5173"}},
    supports_credentials=True,
    allow_headers=["Content-Type", "Authorization"]
)

project_root = os.path.abspath(os.path.join(base_dir, '..'))  # Going one level up from backend
instance_folder = os.path.join(project_root, 'instance')

if not os.path.exists(instance_folder):
    os.makedirs(instance_folder)

db_path = os.path.join(instance_folder, 'database.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config["SECRET_KEY"] = "super-secret"
app.config["JWT_SECRET_KEY"] = "ppaproject"
app.config["JWT_ACCESS_TOKEN_EXPIRES"]=timedelta(hours=12)

app.config['CACHE_TYPE'] = 'redis'
app.config['CACHE_REDIS_HOST'] = '127.0.0.1'
app.config['CACHE_REDIS_PORT'] = 6379
app.config['CACHE_REDIS_DB'] = 0
app.config['CACHE_DEFAULT_TIMEOUT'] = 300
app.config['CACHE_REDIS_URL'] = "redis://localhost:6379"

app.config.update(
    CELERY=dict(
        broker_url='redis://localhost:6379/0',
        result_backend='redis://localhost:6379/0',
        task_ignore_result=True,
    ),
)


db.init_app(app)
api=Api(app)

jwt=JWTManager(app)

# cache.init_app(app)
#celery_init_app(app)
# from task import daily_remainder






with app.app_context():
    db.create_all()

    existing_admin = Admin.query.filter_by(email='admin@gmail.com').first()
    if not existing_admin:
        default_username = 'admin@gmail.com'
        default_password = generate_password_hash("password")

        default_admin = Admin(
        email=default_username,
        password=default_password)
        db.session.add(default_admin)
        db.session.commit()



# @app.route('/test_cache')
# @cache.cached(timeout=10)
# def test_cache():
#     time.sleep(10)
#     return f"Testing is working {time.time()}"






class Home():
    def get(self):
        return {"message": "Welcome to the Placement Portal API!"}, 200
    
    def post(self):
        data = request.get_json()
        return {"message": "Data received", "data": data}, 200



@app.route('/api/class', methods=['GET', 'POST'])
def home_class():
    
    
    if request.method == 'GET':
        return Home().get()
    elif request.method == 'POST':
        return Home().post()









api.add_resource(AdminDashboardAPI, "/api/admin/dashboard")
api.add_resource(AdminCompanyListAPI, "/api/admin/companies")
api.add_resource(PendingCompanyListAPI, "/api/admin/pending-companies")
api.add_resource(AdminDriveListAPI, "/api/admin/drives")
api.add_resource(CompleteDriveAPI, "/api/admin/drives/<int:drive_id>/complete")
api.add_resource(AdminApplicationListAPI, "/api/admin/applications")
api.add_resource(
    CompanyCompleteDriveAPI,
    "/api/company/drives/<int:drive_id>/complete"
)
api.add_resource(RejectCompanyAPI,"/api/admin/company/<int:company_id>/reject")    
api.add_resource(ApproveCompanyAPI, "/api/admin/company/<int:company_id>/approve")
api.add_resource(BlockCompanyAPI, "/api/admin/company/<int:company_id>/block")
api.add_resource(RestoreCompanyAPI,"/api/admin/company/<int:company_id>/restore")
api.add_resource(StudentListAPI, "/api/admin/students")
api.add_resource(BlockStudentAPI, "/api/admin/student/<int:student_id>/block")
api.add_resource(RestoreStudentAPI, "/api/admin/student/<int:student_id>/restore")
api.add_resource(LoginAPI, "/api/login")


api.add_resource(StudentSignupAPI, "/api/student/signup")
api.add_resource(CompanyDashboardAPI,"/api/company/dashboard")
api.add_resource(CreateDriveAPI, "/api/company/drives")
api.add_resource(CompanyDrivesAPI, "/api/company/drives")
api.add_resource(CompanySignupAPI, "/api/company/signup")   
api.add_resource(StudentDashboardAPI, "/api/student/dashboard")
api.add_resource(StudentDriveListAPI, "/api/student/drives")
api.add_resource(StudentCompanyDetailsAPI, "/api/student/company/<int:company_id>")
api.add_resource(PlacementDriveListAPI, "/api/placement-drives")
api.add_resource(PlacementDriveDetailsAPI,"/api/drives/<int:drive_id>")
api.add_resource(ActivePlacementDriveAPI, "/api/active-drives")
api.add_resource(UpcomingDriveAPI,"/api/drives/upcoming")
api.add_resource(SearchPlacementDriveAPI,"/api/drives/search")
api.add_resource(FilterPlacementDriveAPI,"/api/drives/filter")
api.add_resource(ApplicationListAPI,"/api/applications")
api.add_resource(ApplicationDetailsAPI,"/api/applications/<int:application_id>")
api.add_resource(MyApplicationsAPI,"/api/student/applications")
api.add_resource(DeleteApplicationAPI,"/api/applications/<int:application_id>")

api.add_resource(ApproveDriveAPI, "/api/admin/drives/<int:drive_id>/approve")
api.add_resource(RejectDriveAPI, "/api/admin/drives/<int:drive_id>/reject")
api.add_resource(SearchCompanyAPI, "/api/admin/company/search")
api.add_resource(SearchStudentAPI, "/api/admin/student/search")

api.add_resource(CompanyApplicationsAPI, "/api/company/applications")
api.add_resource(UpdateApplicationStatusAPI, "/api/company/applications/<int:application_id>/status")
api.add_resource(ScheduleInterviewAPI,"/api/company/applications/<int:application_id>/interview")
api.add_resource(StudentUpdateProfileAPI, "/api/student/profile")
api.add_resource(UploadResumeAPI, "/api/student/resume")
api.add_resource(ApplyDriveAPI, "/api/student/drives/<int:drive_id>/apply")
api.add_resource(
    PlacementStatisticsAPI,
    "/api/admin/statistics"
)

api.add_resource(
    PlacementReportAPI,
    "/api/admin/reports"
)

if __name__=='__main__':
    app.run(debug=True)

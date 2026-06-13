from flask import Flask,request
from flask_restful import Resource,Api
import redis
import os
import time
from models import db,Users
from datetime import timedelta
from flask_jwt_extended import JWTManager
# from worker import celery
# from worker import celery_init_app, celery_app
# from flask_cors import CORS 



base_dir=os.path.abspath(os.path.dirname(__file__))

app=Flask(__name__)
# CORS(app)
# CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True)
# CORS(
#     app,
#     resources={r"/*": {"origins": "http://localhost:5173"}},
#     supports_credentials=True,
#     allow_headers=["Content-Type", "Authorization"]
# )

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

# app.config.update(
#     CELERY=dict(
#         broker_url='redis://localhost:6379/0',
#         result_backend='redis://localhost:6379/0',
#         task_ignore_result=True,
#     ),
# )


db.init_app(app)
api=Api(app)


jwt=JWTManager(app)

# cache.init_app(app)
# celery_init_app(app)
# from task import daily_remainder




with app.app_context():
    db.create_all()

    


# @app.route('/test_cache')
# @cache.cached(timeout=10)
# def test_cache():
#     time.sleep(10)
#     return f"Testing is working {time.time()}"




@app.route('/api/', methods=['GET'])
def home():
    return "Welcome to the Trekking API", 200


class Home():
    def welcome(self):
        return "Welcome to the new Trekking API", 200


house_api = Home()
@app.route('/api/class', methods=['GET'])
def home_class():
    return house_api.get()







if __name__=='__main__':
    app.run(debug=True)
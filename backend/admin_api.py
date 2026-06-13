from flask import request, current_app as app
from flask_restful import Resource, Api
from flask_jwt_extended import get_jwt_identity, create_access_token, jwt_required
from models import db, User, Trek, Booking, StaffProfile



 
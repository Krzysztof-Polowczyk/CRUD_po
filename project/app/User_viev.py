from flask import current_app, request
from flask.views import MethodView
from flask import request
from project.app.controlers import *
from project.app.data_base.models import *

class User_Views(MethodView):
    def __init__(self, control: Controlers):
        self.control = control

    def post(self, iner_request = request):
        
        iner_request_j = dict(iner_request.json)
        self.control.add_user(User_to_add(username=iner_request_j["name"], role=iner_request_j["role"], created_at=iner_request_j["created_at"]))
        return [200]


        

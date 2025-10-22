from dataclasses import dataclass
import datetime


from flask import current_app, request, jsonify
from flask.views import MethodView
from project.app.controlers import *

from project.app.data_base.models import *

class Task_Views(MethodView):
    def __init__(self, control: Controlers):
        self.control = control

    def get(self, iner_request=request):
        tasks = self.control.get_tasks()
        return jsonify(tasks), 200

    def post(self, iner_request=request):
        data = iner_request.json
        to_add = Task_to_add(
            task_name=data.get("task_name"),
            priority=data.get("priority", "medium"),
            due_date=data.get("due_date")  # optional
        )
        self.control.add_task(to_add)
        return [200]

    def patch(self, iner_request=request):
        data = iner_request.json
        self.control.patch_task(data)
        return  [200]

    def delete(self, iner_request=request):
        task_id = iner_request.args.get("task_id")
        self.control.del_task(int(task_id))
        return [200]
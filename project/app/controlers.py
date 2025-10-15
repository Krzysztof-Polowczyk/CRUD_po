from project.app.data_base.models import *
from project.app.repositorys import *
import json

class Controlers:

    def __init__(self, repo: Persitance):
        self.repo : Persitance = repo

    def add_user(self, user: User_to_add):
        self.repo.add_user(user)

    def add_task(self, task:Task_to_add):
        self.repo.add_task(task)
    
    def get_tasks(self) -> list[Task]:
        out = []
        for task in self.repo.get_all_tasks():
            out.append(task.__str__())
        return out

    def patch_task(self, to_pathc_with: dict):
        to_patch = list(filter(lambda x: x.task_id == to_pathc_with.task_id ,self.repo.get_all_tasks()))[0]
        for key, val in to_pathc_with:
            to_patch[key] = val
        self.repo.replane_task(to_patch)

    def del_task(slef,task_id: int):
        slef.repo.delete_task(task_id)



from project.app.data_base.models import *
import datetime
#    user = User(username="Adam", role="Mickiewicz", created_at=datetime.datetime.utcnow())
from dataclasses import dataclass



@dataclass
class User_to_add:
    username: String(50)
    role: String(50)
    created_at: TIMESTAMP

@dataclass
class Task_to_add:
    task_name : String(50)
    user_id : Integer
    created_at : TIMESTAMP
    due_date : Date
    status : Enum('pending', 'in-progress', 'completed', name="task_status_enum") = "pending"
    priority : Enum('low', 'medium', 'high', name="priority_enum") = 'medium'



class Persitance:
    def __init__(self, session):
        self.session = session

    def get_all_users(self) -> list[User]:             
        return self.session.query(User).all()
    
    def add_user(self, user_to_add: User_to_add) -> None: 
        user = User(username=user_to_add.username, role=user_to_add.role, created_at=user_to_add.created_at)
        self.session.add(user)
        self.session.commit()

    
    def get_all_tasks(self) -> list[Task]:             
        return self.session.query(Task).all()
    
    def add_task(self, task: Task_to_add):
        task = Task(task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority )
        self.session.add(task)
        self.session.commit()

    def delete_task(self, task_id: int):
        Task.query.filter(User.id == 123).delete()
        task = self.session.query(Task).filter_by(task_id=task_id).first() 
        self.session.delete(task)
        self.session.commit()
    

    def replane_task(self, new_task: Task):
        self.session.merge(new_task)
        self.session.commit()

    
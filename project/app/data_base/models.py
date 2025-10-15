from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import *

Base = declarative_base()
class Task(Base):
    __tablename__ = "tasks"

    task_id = Column(Integer, primary_key=True, autoincrement=True)
    task_name = Column(String(50))
    user_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(TIMESTAMP)
    due_date = Column(Date)
    status = Column(Enum('pending', 'in-progress', 'completed', name="task_status_enum"), default='pending')
    priority = Column(Enum('low', 'medium', 'high', name="priority_enum"), default='medium')
    user = relationship("User", back_populates="task")

    def __str__(self):
        return (
            f"<Task(id={self.task_id}, "
            f"name='{self.task_name}', "
            f"status='{self.status}', "
            f"priority='{self.priority}', "
            f"due_date={self.due_date})>"
        )

    def __eq__(self, other):
        if not isinstance(other, Task):
            return False
        return (
            self.task_id == other.task_id and
            self.task_name == other.task_name and
            self.user_id == other.user_id and
            self.created_at == other.created_at and
            self.status == other.status and
            self.priority == other.priority
        )
    

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, autoincrement=True)
    username = Column(String(50))
    role = Column(String(50))
    created_at = Column(TIMESTAMP)
    task = relationship("Task", back_populates="user")

    def __eq__(self, other):

        if not isinstance(other, User):
            return NotImplemented
        return (
            self.id == other.id and
            self.username == other.username and
            self.role == other.role
        )






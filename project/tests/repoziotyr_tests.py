

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from project.app.repositorys import * 
import datetime

@pytest.fixture
def repo() -> Persitance:
    DATABASE_URL = "postgresql://admin:admin@localhost:5431/db"
    engine = create_engine(DATABASE_URL)
    Base.metadata.create_all(engine)
    session = scoped_session(sessionmaker(bind=engine))
    Base.query = session.query_property()

    # Truncate all tables, respecting foreign key constraints
    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(text(f'TRUNCATE TABLE "{table.name}" RESTART IDENTITY CASCADE;'))

    repository = Persitance(session)
    yield repository
    session.remove()


    
def test_add_user(repo: Persitance):

    some_time = datetime.datetime.now()
    user_to_add = User_to_add("adam","jan",some_time)
    repo.add_user(user_to_add)
    
    exp = repo.session.query(User).all()
    
    assert exp == [User(id=1,username="adam",role="jan",created_at=some_time)]

def test_get_users(repo: Persitance):
    
    some_time = datetime.datetime.now()
    users = [User(id=1,username="adam",role="jan",created_at=some_time), User(id=2,username="adam",role="pan",created_at=some_time), User(id=3,username="adam",role="jan",created_at=some_time)]
    
    for user in users:
        repo.session.add(user)
    repo.session.commit()
    
    exp = repo.session.query(User).all()
    
    assert exp == users


def test_add_task(repo: Persitance):
    some_time = datetime.datetime.now()

    task = Task_to_add(
        task_name="Finish report",
        user_id=None,
        created_at=some_time,
        due_date=some_time,  
        status="in-progress",        
        priority="high"               
    )
    
    repo.add_task(task)

    repo.session.commit()
    exp = repo.session.query(Task).all()
        
    assert exp == [Task(task_id=1, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority )]




def test_get_tasks(repo: Persitance):
    
    some_time = datetime.datetime.now()
    task = Task_to_add(
        task_name="Finish report",
        user_id=None,
        created_at=some_time,
        due_date=some_time,  
        status="in-progress",        
        priority="high"               
    )
    
    tasks = [
        Task(task_id=1, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=2, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=3, task_name="jan", user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority )
    ]
    for task in tasks:
        repo.session.add(task)
    repo.session.commit()
    
    exp = repo.get_all_tasks()
    
    assert exp == tasks

def test_dell_tasks(repo: Persitance):
    
    some_time = datetime.datetime.now()
    task = Task_to_add(
        task_name="Finish report",
        user_id=None,
        created_at=some_time,
        due_date=some_time,  
        status="in-progress",        
        priority="high"               
    )
    
    tasks = [
        Task(task_id=1, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=2, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=3, task_name="jan", user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority )
    ]
    for task_in in tasks:
        repo.session.add(task_in)
    repo.session.commit()
    
    repo.delete_task(3)
    exp = repo.session.query(Task).all()
    assert exp == tasks[0:2]


def test_patch_tasks(repo: Persitance):
    
    some_time = datetime.datetime.now()
    task = Task_to_add(
        task_name="Finish report",
        user_id=None,
        created_at=some_time,
        due_date=some_time            
    )
    
    tasks = [
        Task(task_id=1, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=2, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=3, task_name="jan", user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority )
    ]

    for task_in in tasks:
        repo.session.add(task_in)
    repo.session.commit()

    tasks = [
        Task(task_id=1, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
        Task(task_id=2, task_name=task.task_name, user_id = task.user_id, created_at = task.created_at, due_date=task.due_date, status=task.status , priority=task.priority ),
    ]

    repo.replane_task(Task(task_id=3, task_name="adam", user_id = None, created_at = some_time, due_date=some_time))
    exp = repo.session.query(Task).all()
    assert exp == tasks[0:2] + [Task(task_id=3, task_name="adam", user_id = None, created_at = some_time, due_date=some_time, status = "pending", priority = "medium")]

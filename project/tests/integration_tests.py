import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from project.app.repositorys import * 
from project.app.app import *
import datetime


settings = Settings(
    DATABASE_URL = "postgresql://admin:admin@localhost:5431/db"
)






@pytest.fixture
def context():
    engine = create_engine(settings.DATABASE_URL)
    Base.metadata.create_all(engine)
    session = scoped_session(sessionmaker(bind=engine))
    Base.query = session.query_property()

    with engine.begin() as conn:
        for table in reversed(Base.metadata.sorted_tables):
            conn.execute(text(f'TRUNCATE TABLE "{table.name}" RESTART IDENTITY CASCADE;'))


    repo = Persitance(session)
    control = Controlers(repo)

    User_Views.control = control
    Task_Views.control = control
    user_view = User_Views.as_view("user")
    task_view = Task_Views.as_view("task")

    app = AppFlask(__name__, settings=settings)


    app.add_url_rule("/user", view_func=user_view, methods=["POST"])
    app.add_url_rule("/task", view_func=task_view, methods=["GET", "POST","PATCH","DELETE"])
    yield app.test_client(), session
    session.remove()


def test_user_get(context):
    client, session = context
    some_time = datetime.datetime.now()
    assert 200 == client.post("/user", json={"name": "jan","role": "alex", "created_at": some_time}).status_code
    assert session.query(User).all() == [User(id=1, username="jan", role="alex", created_at=some_time)]

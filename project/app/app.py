import os
from dataclasses import dataclass

from flask import Flask, current_app
from sqlalchemy import create_engine
from sqlalchemy.orm import scoped_session, sessionmaker
from project.app.User_viev import *
from project.app.Task_viev import *
from project.app.data_base.models import *
from project.app.controlers import *


@dataclass
class Settings:
    DATABASE_URL: str



class AppFlask(Flask):
    def __init__(
        self,
        import_name: str,
        settings: Settings,
        static_url_path: str | None = None,
        static_folder: str | os.PathLike[str] | None = "static",
        static_host: str | None = None,
        host_matching: bool = False,
        subdomain_matching: bool = False,
        template_folder: str | os.PathLike[str] | None = "templates",
        instance_path: str | None = None,
        instance_relative_config: bool = False,
        root_path: str | None = None,
    ) -> None:
        super().__init__(
            import_name=import_name,
            static_url_path=static_url_path,
            static_folder=static_folder,
            static_host=static_host,
            host_matching=host_matching,
            subdomain_matching=subdomain_matching,
            template_folder=template_folder,
            instance_path=instance_path,
            instance_relative_config=instance_relative_config,
            root_path=root_path,
        )
        self._settings = settings
        self._session = None
        self._repo = None
        self._controler = None


    def run(self, *args, **kwargs) -> None:
        # Database initialization
        engine = create_engine(self._settings.DATABASE_URL)
        Base.metadata.create_all(engine)
        # Session setup
        self._session = scoped_session(sessionmaker(engine))
        Base.query = self._session.query_property()
        # Invoke run method from base class
        self._repo = Persitance(self._session)
        self._controler = Controlers(self._repo)
        super().run(*args, **kwargs)



settings = Settings(
    DATABASE_URL="postgresql://admin:admin@localhost:5434/po_db"
)

app = AppFlask(__name__, settings=settings)

user_view = User_Views.as_view("user", app._controler)
task_view = Task_Views.as_view("task", app._controler)

app.add_url_rule("/user", view_func=user_view, methods=["POST"])
app.add_url_rule("/task", view_func=task_view, methods=["GET", "POST","PATCH","DELETE"])

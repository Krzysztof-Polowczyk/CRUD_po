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



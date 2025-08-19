import pymysql

from typing import Optional, Type
from types import TracebackType


class DBConnectionManager:
    def __init__(self, host: str, user: str, password: str, port: int, db: str) -> None:
        self.host = host
        self.user = user
        self.password = password
        self.port = port
        self.db = db

    def __enter__(self):
        self.connection = pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            port=self.port,
            db=self.db,
        )
        print(f"--> You are successfully connected with database {self.db}!")
        return self.connection

    def __exit__(
        self,
        exc_type: Optional[Type[BaseException]],
        exc_val: Optional[BaseException],
        exc_tb: Optional[TracebackType],
    ) -> None:
        if exc_type:
            print("--> Ops... Something went wrong!")
            self.connection.rollback()
        else:
            print("--> Your changes were committed!")
            self.connection.commit()
        self.connection.close()

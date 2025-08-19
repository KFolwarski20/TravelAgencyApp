from travel_agency.database_connection_manager import DBConnectionManager


class RegisterLogic:
    @staticmethod
    def check_exists_of_username(login: str) -> bool:

        with DBConnectionManager(
            host="localhost",
            user="konradfolwarski",
            password="",
            port=3306,
            db="ApplicationUsers",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute(
                "SELECT user_login FROM TravelAgencyUsers " "WHERE user_login=%s", login
            )
            output = cursor.fetchall()

            if len(output) == 0:
                return False
            elif len(output) == 1:
                return True
            else:
                raise ValueError("Something went wrong!")

    @staticmethod
    def create_account(login: str, password: str) -> None:

        with DBConnectionManager(
            host="localhost",
            user="konradfolwarski",
            password="",
            port=3306,
            db="ApplicationUsers",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute(
                "INSERT INTO TravelAgencyUsers (user_id, user_login, user_password) "
                "VALUES (default, %s, %s)",
                (login, password),
            )
            cursor.fetchall()

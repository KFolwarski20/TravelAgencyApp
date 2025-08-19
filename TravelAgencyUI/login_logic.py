from travel_agency.database_connection_manager import DBConnectionManager


class LoginLogic:
    @staticmethod
    def check_user_login_and_password(login: str, password: str) -> bool:
        with DBConnectionManager(
            host="localhost",
            user="konradfolwarski",
            password="",
            port=3306,
            db="ApplicationUsers",
        ) as db_connect:
            cursor = db_connect.cursor()
            cursor.execute(
                "SELECT user_login FROM TravelAgencyUsers "
                "WHERE user_login=%s AND user_password=%s",
                (login, password),
            )
            output = cursor.fetchall()

            if len(output) == 0:
                return False
            elif len(output) == 1:
                return True
            else:
                raise ValueError("Something went wrong!")

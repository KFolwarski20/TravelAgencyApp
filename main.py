from travel_agency.database_connection_manager import DBConnectionManager


def run_example() -> None:
    with DBConnectionManager(
        host="localhost",
        user="konradfolwarski",
        password="",
        port=3306,
        db="TravelAgency",
    ) as db_connect:
        cursor = db_connect.cursor()
        cursor.execute("SHOW TABLES;")
        output = cursor.fetchall()
        print(output)
        cursor.close()


if __name__ == "__main__":
    run_example()

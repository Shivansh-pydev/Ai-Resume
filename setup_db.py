"""Run once to create the SQL Server database."""
import pyodbc
from config import Config


def setup_database():
    """Connect to SQL Server and create the resume_screening database."""
    server = Config.SQL_SERVER
    database = Config.SQL_DATABASE

    try:
        conn_str = (
            f"DRIVER={{ODBC Driver 17 for SQL Server}};"
            f"SERVER={server};"
            f"DATABASE=master;"
            f"Trusted_Connection=yes;"
        )
        conn = pyodbc.connect(conn_str, autocommit=True)
        cursor = conn.cursor()

        cursor.execute(
            "SELECT name FROM sys.databases WHERE name = ?", (database,)
        )
        if not cursor.fetchone():
            cursor.execute(f"CREATE DATABASE [{database}]")
            print(f"[OK] Database '{database}' created successfully.")
        else:
            print(f"[OK] Database '{database}' already exists.")

        cursor.close()
        conn.close()

    except pyodbc.Error as e:
        print(f"[ERROR] SQL Server connection error: {e}")
        print()
        print("Troubleshooting:")
        print("  1. Make sure SQL Server is running (check Services or SQL Server Configuration Manager)")
        print(f"  2. Verify server name: '{server}'")
        print("     Common names: localhost\\SQLEXPRESS, (localdb)\\MSSQLLocalDB, or just . (dot)")
        print("  3. Make sure 'ODBC Driver 17 for SQL Server' is installed")
        raise


if __name__ == '__main__':
    setup_database()
    print("Now run:  python app.py")

import pyodbc
import os
from dotenv import load_dotenv

load_dotenv()
connection_string = os.getenv("DB_CONNECTION_STRING")


def get_connection():
    conn = pyodbc.connect(connection_string)
    return conn


if __name__ == "__main__":
    try:
        conn = get_connection()
        print("Connection successful!")
        conn.close()
    except Exception as e:
        print("Connection failed:")
        print(e)
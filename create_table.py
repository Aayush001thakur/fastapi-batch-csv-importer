from database import get_connection

def create_students_table():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        IF NOT EXISTS (
            SELECT * FROM sys.tables WHERE name = 'students'
        )
        CREATE TABLE students (
            id INT IDENTITY(1,1) PRIMARY KEY,
            roll VARCHAR(50) NOT NULL,
            name VARCHAR(100) NOT NULL,
            email VARCHAR(100) NOT NULL
        )
    """)

    conn.commit()
    conn.close()
    print("Table created (if not exists).")


if __name__ == "__main__":
    create_students_table()
from database import get_connection

def insert_student(roll, name, email):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (roll, name, email) VALUES (?, ?, ?)",
        roll, name, email
    )

    conn.commit()
    conn.close()


def insert_multiple_students(students):
    conn = get_connection()
    cursor = conn.cursor()

    for student in students:
        cursor.execute(
            "INSERT INTO students (roll, name, email) VALUES (?, ?, ?)",
            student["roll"],
            student["name"],
            student["email"]
        )

    conn.commit()
    conn.close()
    print(f"{len(students)} students inserted successfully!")
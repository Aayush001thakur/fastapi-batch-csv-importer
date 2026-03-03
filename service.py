from excel_parser import csv_reader
from validator import validate_Student
from repository import insert_multiple_students


def import_students(file_path):
    students = csv_reader(file_path)
    valid_students, invalid_students = validate_Student(students)

    if valid_students:
        insert_multiple_students(valid_students)
    if invalid_students:
        insert_multiple_students(invalid_students)

    print("Import finished.")
    print("Valid:", len(valid_students))
    print("Invalid:", len(invalid_students))


if __name__ == "__main__":
    import os

if __name__ == "__main__":

    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(base_dir, "sample_template.csv")

    import_students(file_path)
def validate_Student(students):
    valid_students = []
    invalid_students = []
    errors = []
    for student in students:
        

        roll = str(student.get("roll", "")).strip()
        if not roll.isdigit():
            errors.append("Roll must be numeric")

        name = str(student.get("name", "")).strip()
        if not name:
            errors.append("Name is empty")

        email = str(student.get("email", "")).strip()
        if "@" not in email:
            errors.append("Email is invalid")

        if errors:
            invalid_students.append({"student": student, "errors": errors})
        else:
            valid_students.append(student)

    return valid_students, invalid_students
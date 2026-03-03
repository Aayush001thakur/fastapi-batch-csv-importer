
def validate_Student(students):
    valid_students = []
    processed_students = []
    
    for student in students:
        errors = []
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
            student["Import Status"] = "Failed: " + ", " .join(errors)
        else:
            student["Import Status"] = "Success"
            valid_students.append(student)
        
        processed_students.append(student)

    return valid_students, processed_students
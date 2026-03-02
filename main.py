from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi import UploadFile , File ,HTTPException
from template_generator import generate_student_template
from excel_parser import parse_uploaded_csv
from validator import validate_Student
from repository import insert_multiple_students
app = FastAPI()

@app.get("/download/student-template")
def download_template():
    excel_file = generate_student_template()

    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={
            "Content-Disposition": "attachment; filename=student_template.xlsx"
        }
    )
@app.post("/upload/Students")
def upload_student(file: UploadFile = File(...)):
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code= 400 , detail= "Only csv file are allowed")
    students = parse_uploaded_csv(file)
    valid_students, invalid_students = validate_Student(students)
    inserted_count = 0
    if valid_students:
        insert_multiple_students(valid_students)
        inserted_count = len(valid_students)

    return{
        "total_rows": len(students),
         "inserted": inserted_count,
        "failed": len(invalid_students),
        "errors": invalid_students
    }

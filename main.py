from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
import csv
import os

from template_generator import generate_student_template
from excel_parser import parse_uploaded_csv
from validator import validate_Student
from repository import insert_multiple_students

app = FastAPI()


# -------------------------
# Download Template Endpoint
# -------------------------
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


# -------------------------
# Upload CSV Endpoint
# -------------------------
@app.post("/upload/Students")
def upload_student(file: UploadFile = File(...)):

    # 1️⃣ Validate file type
    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed"
        )

    # 2️⃣ Parse uploaded CSV
    students = parse_uploaded_csv(file)

    if not students:
        raise HTTPException(
            status_code=400,
            detail="Uploaded CSV is empty"
        )

    # 3️⃣ Validate students
    valid_students, processed_students = validate_Student(students)

    # 4️⃣ Insert valid students
    if valid_students:
        insert_multiple_students(valid_students)

    # 5️⃣ Generate result CSV with Import Status column
    result_file_path = "import_result.csv"
    fieldnames = processed_students[0].keys()

    with open(result_file_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(processed_students)

    # 6️⃣ Return downloadable file
    return FileResponse(
        path=result_file_path,
        filename="import_result.csv",
        media_type="text/csv"
    )
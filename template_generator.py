from openpyxl import Workbook
from io import BytesIO
def generate_student_template():
    wb = Workbook()
    ws = wb.active
    ws.title = "Students"
    ws.append(["roll", "name", "email", "class"])
    ws.append(["101", "John Doe", "john@example.com", "10-A"])

    file_stream = BytesIO()
    wb.save(file_stream)
    file_stream.seek(0)
    return file_stream
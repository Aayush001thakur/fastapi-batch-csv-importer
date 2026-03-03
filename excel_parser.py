import csv
from io import TextIOWrapper
def csv_reader(a):
    with open(a, 'r') as csvfile:
        print("File opened successfully")
        reader = csv.DictReader(csvfile)
        students = []
        for row in reader:
            students.append(row)
        return students
def parse_uploaded_csv(file):
    students = []
    text_file = TextIOWrapper(file.file , encoding= "utf-8")
    reader = csv.DictReader(text_file)

    for row in reader:
        students.append(row)

    return students
    
def generate_result_csv(data, file_path):
    fieldnames = data[0].keys()

    with open(file_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)
import csv
import os

filename = "records.csv"
fields = ["student_name", "roll_no", "program", "year", "group"]

student_name = input("Enter student name: ")
roll_no = input("Enter roll no: ")
program = input("Enter program: ")
year = input("Enter year: ")
group = input("Enter group: ")

file_exists = os.path.isfile(filename)

with open(filename, "a", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    if not file_exists:
        writer.writeheader()
    writer.writerow({
        "student_name": student_name,
        "roll_no": roll_no,
        "program": program,
        "year": year,
        "group": group
    })

print("Record added successfully.")
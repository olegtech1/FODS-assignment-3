import csv

filename = "records.csv"

try:
    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)
        print("Contents of records.csv")
        print("-" * 60)
        for row in reader:
            print("Student Name   :", row["student_name"])
            print("Roll No        :", row["roll_no"])
            print("Program        :", row["program"])
            print("Year           :", row["year"])
            print("Group          :", row["group"])
            print("-" * 60)
except FileNotFoundError:
    print("The file records.csv does not exist.")
import csv

class Staff:
    def __init__(self):
        self.emp_id = input("Enter employee ID: ")
        self.full_name = input("Enter full name: ")
        self.address = input("Enter address: ")
        self.phone_number = input("Enter phone number: ")
        self.marital_status = input("Enter marital status: ")
        self.dependents = input("Enter number of dependents: ")
        self.salary = input("Enter salary: ")

    def to_list(self):
        return [
            self.emp_id,
            self.full_name,
            self.address,
            self.phone_number,
            self.marital_status,
            self.dependents,
            self.salary
        ]

filename = "staff.csv"
fields = ["emp_id", "full_name", "address", "phone_number", "marital_status", "dependents", "salary"]
staff_list = []

try:
    n = int(input("Enter number of staff members: "))
    for _ in range(n):
        staff = Staff()
        staff_list.append(staff)

    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(fields)
        for staff in staff_list:
            writer.writerow(staff.to_list())

    print("Staff data saved successfully.")

    print("\nList of Staff")
    print("-" * 70)
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))

except Exception as e:
    print("An error occurred:", e)
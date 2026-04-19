class Learner:
    def __init__(self):
        self.roll_no = input("Enter roll no: ")
        self.full_name = input("Enter full name: ")
        self.address = input("Enter address: ")
        self.enrollment_year = input("Enter enrollment year: ")
        self.program = input("Enter program: ")
        self.group = input("Enter group: ")

    def display(self):
        print("\nLearner Details")
        print("Roll No         :", self.roll_no)
        print("Full Name       :", self.full_name)
        print("Address         :", self.address)
        print("Enrollment Year :", self.enrollment_year)
        print("Program         :", self.program)
        print("Group           :", self.group)

learner = Learner()
learner.display()
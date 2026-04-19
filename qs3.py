from datetime import datetime

filename = "operations.txt"

while True:
    numbers = list(map(float, input("Enter integers separated by space: ").split()))

    if len(numbers) < 2:
        print("Please enter at least two numbers.")
        continue

    addition = sum(numbers)
    subtraction = numbers[0]
    for n in numbers[1:]:
        subtraction -= n

    multiplication = 1
    for n in numbers:
        multiplication *= n

    division = numbers[0]
    try:
        for n in numbers[1:]:
            division /= n
    except ZeroDivisionError:
        division = "Undefined (division by zero)"

    with open(filename, "a") as file:
        file.write(f"\nDate and Time: {datetime.now()}\n")
        file.write(f"Numbers: {numbers}\n")
        file.write(f"Addition: {addition}\n")
        file.write(f"Subtraction: {subtraction}\n")
        file.write(f"Multiplication: {multiplication}\n")
        file.write(f"Division: {division}\n")
        file.write("-" * 50 + "\n")

    choice = input("Do you want to continue? (yes/no): ").lower()
    if choice != "yes":
        break

print("\nContents of file:")
print("-" * 50)

with open(filename, "r") as file:
    print(file.read())
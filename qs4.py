input_file = input("Enter input file name: ")
output_file = input("Enter output file name: ")

try:
    with open(input_file, "r") as f1:
        content = f1.read()

    try:
        with open(output_file, "x") as f2:
            f2.write(content)
        print("File copied successfully.")
    except FileExistsError:
        print("Error: Output file already exists.")

except FileNotFoundError:
    print("Error: Input file does not exist.")
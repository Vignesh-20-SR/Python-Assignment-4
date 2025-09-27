# Task 2: Write and Append Data to a File

def write_to_file(filename, text):
    with open(filename, "w") as file:
        file.write(text + "\n")
    print(f"Data successfully written to {filename}.")

def append_to_file(filename, text):
    with open(filename, "a") as file:
        file.write(text + "\n")
    print("Data successfully appended.")

def read_file(filename):
    with open(filename, "r") as file:
        print(f"\nFinal content of {filename}:")
        print(file.read())

if __name__ == "__main__":
    filename = "output.txt"
    user_text = input("Enter text to write to the file: ")
    write_to_file(filename, user_text)
    additional_text = input("Enter additional text to append: ")
    append_to_file(filename, additional_text)
    read_file(filename)

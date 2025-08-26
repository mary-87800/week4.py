File Handling Challenges in Python

This project demonstrates two small challenges in Python:

File Read & Write Challenge 🖋️

Error Handling Lab 🧪

Both are explained separately below.

🖋️ 1. File Read & Write Challenge
📌 Description

This program reads the contents of a file, modifies them, and writes the modified version to a new file.

📝 Code
# File Read & Write Challenge

# Read from the original file
with open("input.txt", "r") as f:
    content = f.read()

# Modify content (example: make it uppercase)
modified_content = content.upper()

# Write the modified content to a new file
with open("output.txt", "w") as f:
    f.write("=== MODIFIED CONTENT ===\n")
    f.write(modified_content)

print("✅ File processed successfully. Check output.txt")

▶️ How to Run

Create a file called input.txt with some text.

Run the program.

Check the new file output.txt for the modified text.

🧪 2. Error Handling Lab
📌 Description

This program asks the user for a filename and handles errors if the file doesn’t exist or can’t be read.

📝 Code
# Error Handling Lab

filename = input("Enter the filename you want to read: ")

try:
    with open(filename, "r") as f:
        content = f.read()
        print("\n📄 File Content:")
        print(content)

except FileNotFoundError:
    print(f"❌ Error: The file '{filename}' does not exist.")
except PermissionError:
    print(f"❌ Error: You don't have permission to read '{filename}'.")
except Exception as e:
    print(f"❌ An unexpected error occurred: {e}")

▶️ How to Run

Save the program in a Python file (e.g., error_lab.py).

Run it:

python error_lab.py


Enter a filename to test:

If the file exists → the program prints its contents.

If the file doesn’t exist → an error message is shown.

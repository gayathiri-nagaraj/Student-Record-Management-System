
# MODULE 02 - FILE HANDLING

# 1. Write to a file
with open("sample.txt", "w") as file:
    file.write("Welcome to Python File Handling!\n")
    file.write("Learning Python step by step.")

print("File created successfully!")


# 2. Read from a file
with open("sample.txt", "r") as file:
    content = file.read()

print("\nFile Content:")
print(content)


# 3. Append data to a file
with open("sample.txt", "a") as file:
    file.write("\nThis is an additional line.")

print("\nData appended successfully!")


# 4. Read line by line
with open("sample.txt", "r") as file:
    print("\nReading Line by Line:")

    for line in file:
        print(line.strip())


# 5. Count the number of lines
with open("sample.txt", "r") as file:
    lines = file.readlines()

print("\nTotal Lines:", len(lines))


# 6. Check whether file exists
import os

if os.path.exists("sample.txt"):
    print("File exists!")
else:
    print("File does not exist!")


# 7. Get file name and size
if os.path.exists("sample.txt"):
    print("File Name:", os.path.basename("sample.txt"))
    print("File Size:", os.path.getsize("sample.txt"), "bytes")

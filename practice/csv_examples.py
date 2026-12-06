
# MODULE 02 - CSV FILE HANDLING

import csv

# 1. Write data into CSV file
students = [
    ["ID", "Name", "Age", "Department"],
    [101, "Arun", 19, "CSE"],
    [102, "Priya", 20, "ECE"],
    [103, "Kavi", 19, "IT"]
]

with open("students_data.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)

print("CSV file created successfully!")


# 2. Read CSV file
with open("students_data.csv", "r") as file:
    reader = csv.reader(file)

    print("\nStudent Records:")

    for row in reader:
        print(row)


# 3. Append a new student
new_student = [104, "Sample Student", 19, "CSE"]

with open("students_data.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(new_student)

print("\nNew student added successfully!")


# 4. Read using DictReader
with open("students_data.csv", "r") as file:
    reader = csv.DictReader(file)

    print("\nStudent Details:")

    for row in reader:
        print("ID:", row["ID"])
        print("Name:", row["Name"])
        print("Age:", row["Age"])
        print("Department:", row["Department"])
        print("-------------------")

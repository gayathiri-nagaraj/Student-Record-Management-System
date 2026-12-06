
# MODULE 02 - JSON FILE HANDLING

import json

# 1. Create Student Data
student = {
    "name": "Sample Student",
    "age": 19,
    "college": "Engineering College",
    "department": "CSE"
}

# 2. Write JSON Data
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully!")


# 3. Read JSON Data
with open("student.json", "r") as file:
    data = json.load(file)

print("\nStudent Details:")
print(data)


# 4. Access Individual Values
print("\nName:", data["name"])
print("Age:", data["age"])
print("College:", data["college"])
print("Department:", data["department"])


# 5. Update JSON Data
data["age"] = 20
data["department"] = "Computer Science"

with open("student.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nStudent details updated successfully!")


# 6. Convert Python Dictionary to JSON String
json_string = json.dumps(data, indent=4)
print("\nJSON String:")
print(json_string)


# 7. Convert JSON String to Python Dictionary
python_data = json.loads(json_string)
print("\nPython Dictionary:")
print(python_data)

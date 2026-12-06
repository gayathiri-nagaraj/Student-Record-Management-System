
# MODULE 02 - FUNCTIONS

# 1. Simple Function
def greet():
    print("Hello, Welcome to Python Learning!")

greet()


# 2. Function with Parameters
def greet_user(name):
    print("Hello", name)

greet_user("Gayathiri")


# 3. Function with Return Value
def add(a, b):
    return a + b

result = add(10, 20)
print("Addition:", result)


# 4. Function with Multiple Arguments
def total_marks(*marks):
    return sum(marks)

print("Total Marks:", total_marks(80, 90, 75))


# 5. Function to Calculate Area
def rectangle_area(length, breadth):
    return length * breadth

print("Rectangle Area:", rectangle_area(10, 5))


# 6. Lambda Function
cube = lambda x: x ** 3

print("Cube:", cube(5))


# 7. Function with Default Argument
def student(name, department="CSE"):
    print("Name:", name)
    print("Department:", department)

student("Gayathiri")

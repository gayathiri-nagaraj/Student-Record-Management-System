
# MODULE 02 - LIST COMPREHENSIONS

# 1. Create a list of squares
numbers = [1, 2, 3, 4, 5]

squares = [x ** 2 for x in numbers]
print("Squares:", squares)


# 2. Find even numbers
even_numbers = [x for x in numbers if x % 2 == 0]
print("Even Numbers:", even_numbers)


# 3. Find odd numbers
odd_numbers = [x for x in numbers if x % 2 != 0]
print("Odd Numbers:", odd_numbers)


# 4. Create a list of cubes
cubes = [x ** 3 for x in numbers]
print("Cubes:", cubes)


# 5. Convert names to uppercase
names = ["arun", "priya", "gayathiri"]

uppercase_names = [name.upper() for name in names]
print("Uppercase Names:", uppercase_names)


# 6. Filter marks above 50
marks = [35, 80, 45, 90, 65]

passed_marks = [mark for mark in marks if mark >= 50]
print("Passed Marks:", passed_marks)


# 7. Create multiplication table
table = [5 * x for x in range(1, 11)]
print("Multiplication Table:", table)


# 8. Nested List Comprehension
matrix = [[1, 2], [3, 4], [5, 6]]

flattened = [item for row in matrix for item in row]
print("Flattened List:", flattened)

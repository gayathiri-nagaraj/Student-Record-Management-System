
# MODULE 02 - LAMBDA FUNCTIONS

# 1. Simple Lambda Function
square = lambda x: x * x
print("Square:", square(5))


# 2. Cube using Lambda
cube = lambda x: x ** 3
print("Cube:", cube(4))


# 3. Addition using Lambda
add = lambda a, b: a + b
print("Addition:", add(10, 20))


# 4. Check Even or Odd
check = lambda x: "Even" if x % 2 == 0 else "Odd"
print("Number Check:", check(8))


# 5. Find Maximum Number
maximum = lambda a, b: a if a > b else b
print("Maximum:", maximum(25, 40))


# 6. Lambda with map()
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x ** 2, numbers))
print("Squares:", squares)


# 7. Lambda with filter()
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print("Even Numbers:", even_numbers)


# 8. Lambda with sorted()
students = [("Arun", 85), ("Priya", 95), ("Kavi", 75)]
sorted_students = sorted(students, key=lambda x: x[1])

print("Sorted Students:", sorted_students)

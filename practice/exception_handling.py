
# MODULE 02 - EXCEPTION HANDLING

# 1. ZeroDivisionError
try:
    a = 10
    b = 0
    result = a / b
    print(result)

except ZeroDivisionError:
    print("Cannot divide by zero!")


# 2. Try and Except
try:
    number = int(input("Enter a number: "))
    print("Number:", number)

except ValueError:
    print("Please enter a valid number!")


# 3. Try, Except and Else
try:
    a = 10
    b = 2
    result = a / b

except ZeroDivisionError:
    print("Cannot divide by zero!")

else:
    print("Result:", result)


# 4. Try, Finally
try:
    print("\nExecuting program...")

except Exception:
    print("An error occurred!")

finally:
    print("Program completed!")


# 5. Multiple Exceptions
try:
    number = int(input("\nEnter a number: "))
    result = 100 / number
    print("Result:", result)

except ValueError:
    print("Invalid input! Enter an integer.")

except ZeroDivisionError:
    print("Cannot divide by zero!")


# 6. Raising an Exception
try:
    age = int(input("\nEnter your age: "))

    if age < 0:
        raise ValueError("Age cannot be negative!")

    print("Age:", age)

except ValueError as error:
    print("Error:", error)


# 7. Custom Exception
class InvalidMarksError(Exception):
    pass


try:
    marks = int(input("\nEnter your marks: "))

    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100!")

    print("Marks:", marks)

except ValueError:
    print("Please enter a valid integer!")

except InvalidMarksError as error:
    print("Error:", error)

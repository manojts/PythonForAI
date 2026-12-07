# 1. String input

name = input("Enter your name: ")
print(name)


# 2. Numeric input

age = int(input("Enter your age: "))
salary = float(input("Enter your annual salary: "))

print(age)
print(salary)


# 3. Multiple values

print(name, age, salary)


# 4. Separator

print(name, age, salary, sep=" | ")


# 5. End parameter

print("Hello", end=" ")
print("World")


# 6. String concatenation

print("Employee Name: " + name)


# 7. Format method

print("Name: {}, Age: {}".format(name, age))


# 8. F-strings

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Annual Salary: ${salary:,.2f}")


# 9. Expressions inside f-strings

print(f"Monthly Salary: ${salary / 12:,.2f}")


# 10. Multiline formatting

print(f"""
Employee Details
----------------
Name: {name}
Age: {age}
Annual Salary: ${salary:,.2f}
Monthly Salary: ${salary / 12:,.2f}
""")
# 1. Variable declaration

employee_id = 101
employee_name = "Manoj"
experience = 6.5
salary = 120000.50
is_active = True
department = "Engineering"

print(employee_id)
print(employee_name)
print(experience)
print(salary)
print(is_active)
print(department)


# 2. Checking data types

print(type(employee_id))
print(type(employee_name))
print(type(experience))
print(type(salary))
print(type(is_active))
print(type(department))


# 3. Dynamic typing

employee_id = "EMP101"

print(employee_id)
print(type(employee_id))


# 4. Multiple variable assignments

name, age, salary = "Manoj", 30, 120000.50

print(name)
print(age)
print(salary)


# 5. Assigning the same value to multiple variables

a = b = c = 100

print(a)
print(b)
print(c)


# 6. Variable reassignment

a = 10
b = a
a = 20

print(a)  # 20
print(b)  # 10


# 7. Swapping variables

a = 10
b = 20

a, b = b, a

print(a)  # 20
print(b)  # 10
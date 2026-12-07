import copy


# 1. Immutable integers

a = 10
b = a
a = 20

print(a)
print(b)


# 2. Immutable strings

name = "Manoj"
new_name = name + " Kumar"

print(name)
print(new_name)


# 3. Mutable lists

a = [10, 20, 30]
b = a

b.append(40)

print(a)
print(b)


# 4. Object identity

print(id(a))
print(id(b))
print(a is b)


# 5. Shallow copy

a = [10, 20, 30]
b = a.copy()

b.append(40)

print(a)
print(b)


# 6. Shallow copy with nested lists

a = [[10, 20], [30, 40]]
b = a.copy()

b[0].append(50)

print(a)
print(b)


# 7. Deep copy

a = [[10, 20], [30, 40]]
b = copy.deepcopy(a)

b[0].append(50)

print(a)
print(b)


# 8. Mutable default argument problem

def add_employee(name, employees=[]):
    employees.append(name)
    return employees


print(add_employee("Manoj"))
print(add_employee("John"))


# 9. Correct implementation

def add_employee_safe(name, employees=None):
    if employees is None:
        employees = []

    employees.append(name)
    return employees


print(add_employee_safe("Manoj"))
print(add_employee_safe("John"))
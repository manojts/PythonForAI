# 1. Arithmetic operators

a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


# 2. Negative division

print(-10 // 3)
print(-10 % 3)


# 3. Comparison operators

print(a == b)
print(a != b)
print(a > b)
print(a < b)


# 4. Chained comparison

age = 25

print(18 <= age <= 60)


# 5. Logical operators

is_active = True
is_deleted = False

print(is_active and is_deleted)
print(is_active or is_deleted)
print(not is_active)


# 6. Assignment operators

count = 10

count += 1
print(count)

count -= 1
print(count)


# 7. Identity operators

a = [10, 20]
b = [10, 20]
c = a

print(a == b)
print(a is b)
print(a is c)


# 8. Membership operators

skills = ["Java", "Python", "SQL"]

print("Python" in skills)
print("Angular" not in skills)


# 9. Bitwise operators

print(5 & 3)
print(5 | 3)
print(5 ^ 3)
print(~5)
print(5 << 1)
print(5 >> 1)
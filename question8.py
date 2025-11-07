import random

numbers = [random.randint(1, 20) for _ in range(7)]

print("Generated numbers:", numbers)

count = 0


for num in numbers:
    if num <= 10:
        continue

    print(f"Number greater than 10: {num}")
    count += 1

print(f"Total numbers greater than 10: {count}")
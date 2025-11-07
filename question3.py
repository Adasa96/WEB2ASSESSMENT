# Create a list of numbers from 1 to 10
numbers = list(range(1, 11))

# Loop through each number
for num in numbers:
    # Check if the number is even or odd using modulus
    if num % 2 == 0:
        print(f"Even number: {num}")
    else:
        print(f"Odd number: {num}")
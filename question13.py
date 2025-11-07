user_input = input("Enter any value: ")

if user_input.isdigit():
    value = int(user_input)
elif user_input.replace('.', '', 1).isdigit() and user_input.count('.') < 2:
    value = float(user_input)
else:
    value = user_input  

print("Raw input:", user_input)
print("Data type:", type(value).__name__)

if isinstance(value, int):
    print("It is an integer.")
elif isinstance(value, float):
    print("It is a float.")
elif isinstance(value, str):
    print("It is a string.")
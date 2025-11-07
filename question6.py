# Set stored credentials
stored_email = "sharonadasa1@gmail.com"
stored_password = "12345"

# Ask the user for their login details
email = input("Enter your email: ")
password = input("Enter your password: ")

# Check if both match
if email == stored_email and password == stored_password:
    print("Login successful!")
else:
    print("Invalid credentials!")
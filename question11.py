user_profile = {
    "name": "Adah Sharon",
    "email": "sharonadasa1@gmail.com",
    "verified": False
}

response = input("Has the user verified their account? (yes/no): ").lower()

if response == "yes":
    user_profile["verified"] = True
    print("Updated user profile:", user_profile)
else:
    print("Verification pending.")
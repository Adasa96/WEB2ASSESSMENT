age = int(input("Enter Your Age ")) 
attendee_name = input("Enter your name ")
if int(age) > 18:
    print(f"{attendee_name} Access granted — you receive a complimentary drink!")
elif int(age) >= 16 and int(age) <= 18:
    print(f"{attendee_name} Access granted — enjoy a juice pack! ")
elif int(age) < 16:
    print(f"{attendee_name} Access denied — you’re too young!") 

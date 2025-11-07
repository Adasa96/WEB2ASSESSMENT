score = int(input("Enter your test score (0–100): "))

if score >= 80 and score <= 100:
    print("Excellent")
elif score >= 50 and score <= 79:
    print("Good")
elif score >= 0 and score <= 49:
    print("Needs Improvement")
else:
    print("Invalid score entered.")
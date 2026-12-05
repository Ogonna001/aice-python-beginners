name = input("Enter your name: ").strip().title()
age = int(input("Enter your age: "))
gpa = float(input("Enter your GPA: "))
laptop = input("Do you own a laptop? (yes/no): ").strip().lower()

if age < 16:
    decision = "Not eligible because you are below the minimum age."
elif gpa >= 3.5 and age >= 16 and laptop == "yes":
    decision = "Congratulations! You are admitted."
elif gpa >= 3.5 and age >= 16:
    decision = "Conditionally eligible. A laptop is required."
elif gpa >= 2.5 and age >= 16:
    decision = "Your application needs further review."
else:
    decision = "Sorry, you do not meet the admission requirements."

laptop_status = "Laptop available" if laptop == "yes" else "Laptop not available"

print("\n--- Admission Decision ---")
print(f"Applicant: {name}")
print(f"Age: {age}")
print(f"GPA: {gpa}")
print(f"Laptop status: {laptop_status}")
print(f"Decision: {decision}")

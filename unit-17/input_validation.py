
# Ask the user to enter a score
score = int(input("Enter your score (0-100): "))

# Keep asking until the score is valid
while score < 0 or score > 100:
    print("Invalid score. Please enter a value between 0 and 100.")
    score = int(input("Enter your score (0-100): "))

# Confirm the valid score
print(f"Your score of {score} is valid. Well done!")


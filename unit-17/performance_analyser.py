
# List of student scores
scores = [85, 72, 45, 90, 58, 30] 

# Initialize the accumulators
total = 0
passed = 0
failed = 0

# Analyse each student's score
for score in scores:
    total += score

    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    else:
        grade = "F"

    if score >= 50:
        passed += 1
    else:
        failed += 1

    print(f"Score: {score}, Grade: {grade}")

# Calculate the average score
average = total / len(scores)

# Display the results
print("\nStudent Performance Summary")
print(f"Total students: {len(scores)}")
print(f"Passed students: {passed}")
print(f"Failed students: {failed}")
print(f"Average score: {average:.2f}")


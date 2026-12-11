
# Create a list of student records
cohort = [
    {"name": "Ogonna", "score": 85},
    {"name": "Ada", "score": 92},
    {"name": "Chika", "score": 76},
    {"name": "Emeka", "score": 88},
    {"name": "Ngozi", "score": 95}
]

# Calculate the total score
total = 0

for student in cohort:
    total += student["score"]

# Calculate the average score
average = total / len(cohort)

# Sort a copy of the records by name
sorted_cohort = sorted(cohort, key=lambda student: student["name"])

# Print the analysis
print("COHORT ANALYSIS")
print("--------------------")
print("Number of students:", len(cohort))
print("Total score:", total)
print("Average score:", average)

print("\nSTUDENTS SORTED BY NAME")

for student in sorted_cohort:
    print(student["name"], "-", student["score"])


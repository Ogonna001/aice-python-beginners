
# Creating a dictionary about a developer
developer = {
    "name": "Ogonna",
    "country": "Nigeria",
    "specialisation": "DevOps Engineering",
    "experience": "Beginner",
    "goal": "Become a skilled software engineer"
}

# Looping through the dictionary using .items()
print("Developer Profile")
print("-----------------")

for key, value in developer.items():
    print(f"{key}: {value}")



# Creating a dictionary
developer = {
    "name": "Ogonna",
    "country": "Nigeria",
    "specialisation": "DevOps Engineering"
}

# Adding two new keys
developer["experience"] = "Beginner"
developer["goal"] = "Become a skilled software engineer"

# Updating an existing key
developer["experience"] = "Learning Python and DevOps"

# Removing a key using pop()
removed_goal = developer.pop("goal")
print("Removed goal:", removed_goal)

# Checking whether a key exists before accessing it
if "name" in developer:
    print("Developer name:", developer["name"])
else:
    print("Name not found")

# Displaying the updated dictionary
print("Updated dictionary:", developer)


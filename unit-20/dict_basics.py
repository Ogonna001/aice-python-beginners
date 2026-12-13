
# Creating and accessing a dictionary

person = {
    "name": "Ogonna",
    "country": "Nigeria",
    "age": 25,
    "specialisation": "DevOps Engineering",
    "goal": "Become a skilled software engineer"
}

# Accessing values using their keys
print("Name:", person["name"])
print("Country:", person["country"])
print("Specialisation:", person["specialisation"])

# Safely accessing a missing key with a default value
print("Occupation:", person.get("occupation", "Not specified"))


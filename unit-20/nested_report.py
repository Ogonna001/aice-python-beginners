
# Nested dictionary of African tech hubs
tech_hubs = {
    "Lagos": {
        "country": "Nigeria",
        "developers": 500,
        "specialisation": "Fintech"
    },
    "Nairobi": {
        "country": "Kenya",
        "developers": 350,
        "specialisation": "Agritech"
    },
    "Cape Town": {
        "country": "South Africa",
        "developers": 400,
        "specialisation": "Software Development"
    }
}

# Running total of developers
total_developers = 0

print("AFRICAN TECH HUBS REPORT")
print("------------------------")

# Loop through the outer dictionary
for city, details in tech_hubs.items():
    country = details["country"]
    developers = details["developers"]
    specialisation = details["specialisation"]

    # Add developers to the running total
    total_developers += developers

    # Print a formatted report for each city
    print(f"City: {city} | Country: {country} | "
          f"Developers: {developers} | "
          f"Specialisation: {specialisation}")

print("------------------------")
print(f"Total developers: {total_developers}")


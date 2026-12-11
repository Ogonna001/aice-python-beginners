
# Start with an empty list
shopping_list = []
print("Starting list:", shopping_list)

# Add four items using append()
shopping_list.append("Rice")
shopping_list.append("Beans")
shopping_list.append("Milk")
shopping_list.append("Bread")
print("After append:", shopping_list)

# Insert an item at position 1
shopping_list.insert(1, "Eggs")
print("After insert:", shopping_list)

# Remove and print an item using pop()
removed_item = shopping_list.pop()
print("Removed item:", removed_item)
print("After pop:", shopping_list)


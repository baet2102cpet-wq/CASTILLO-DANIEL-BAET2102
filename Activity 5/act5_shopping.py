#DANIEL IVAN CASTILLO
#BAET 2102
#SHOPPING LIST MANAGER

items_to_buy = ["cereal", "yogurt", "tomatoes"]

items_to_buy.extend(["chicken", "potatoes"])
remove_position = items_to_buy.index("yogurt")
del items_to_buy[remove_position]

remaining_items = len(items_to_buy)

print("Final shopping list:", items_to_buy)
print("Number of items left:", remaining_items)

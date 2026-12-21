# LIST METHODS (These modify the original list directly!)

friends = ["Mahmud", "Apple", 45, 65.5, "Noor", "Abrar"]

# 1. append() -> Adds a new item at the VERY END of the list
friends.append("Towsif")

print (friends)

# 2. insert(index, item) -> Inserts an item at a SPECIFIC index position
friends.insert(4,"Rickta")
print(friends)
# 3. pop(index) -> Removes AND returns the item at that index (removes last item if empty)

friends.pop(4)
print(friends.pop(5))
print(friends)




# 4. remove(value) -> Finds the FIRST matching value and deletes it

friends.remove(3)

print (friends.remove)
# --- Number List Methods ---
numbers = [1, 8, 7, 2, 21, 15]

# 5. sort() -> Arranges numbers from smallest to largest (ascending)
numbers.sort()
print(numbers)

# 6. reverse() -> Flips the current order of the list backward

numbers.reverse()
print(numbers)



numbers.insert(4,20)
print(numbers)


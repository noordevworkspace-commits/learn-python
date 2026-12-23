s = { 2 , 5 , 5 , 6 , 6, "noor"}

print (s , type(s))




# Category            | Methods                                                          | What They Do
# --------------------|------------------------------------------------------------------|---------------------------------------------
# Add / Remove        | .add(), .update(), .remove(), .discard(), .pop(), .clear()       | Modify the items inside a set
# Combine / Compare   | .union(), .intersection(), .difference(), .symmetric_difference()| Create a new set from two sets
# Check Relationships | .issubset(), .issuperset(), .isdisjoint()                        | Return True or False comparing two sets




# 1. s.add(value) -> Adds a single new item to the set 


s.add(566)

print (s , type (s))



# 2. len(s) -> Returns the total number of items in the set 


print (len(s))


# 3. s.remove(value) -> Removes the specified item (crashes with KeyError if missing!)
# s.remove(8)

s.remove(566)

print(s)                 # Output: {1, 2, 3, 566}




# 4. s.pop() -> Removes and returns a RANDOM item from the set (avoid unless needed!)



remove_item = s.pop ()

print (remove_item)




# 5. s.discard(value) -> Safely removes an item (does NOT crash if missing!)
s.discard(666)           # Nothing happens, no error!


print ( s )


# 6. s.clear() -> Empties the entire set -> set()
s.clear()
print (s)




# 7 isdisjoint() -> Checks if two sets have ZERO items in common (True or False)


a = {1, 2, 3}
b = {4, 5, 6}
c = {3, 4, 5}




print(a.isdisjoint(b))    # Output: True (completely separate, no overlap!)
print(a.isdisjoint(c))    # Output: False (they share 3)




# 2. symmetric_difference() -> Keeps items that are in EITHER set, EXCEPT the common ones
#    Shortcut symbol: a ^ c  (Opposite of intersection!)
print(a.symmetric_difference(c))  # Output: {1, 2, 4, 5} (3 is removed because both have it)




# 3. update() -> Adds multiple items from another set/list into the original set directly
nums = {1, 2}
nums.update([3, 4, 5])
print(nums)               # Output: {1, 2, 3, 4, 5}






small = {1, 2}
big = {1, 2, 3, 4}

# 1. issubset() -> "Is the FIRST set completely inside the SECOND set?"
print(small.issubset(big))     # True  (Every item of 'small' is inside 'big')
print(big.issubset(small))     # False ('big' has 3 and 4, which are NOT in 'small')

# 2. issuperset() -> "Does the FIRST set contain EVERY item of the SECOND set?"
print(big.issuperset(small))   # True  ('big' holds all items of 'small')
print(small.issuperset(big))   # False ('small' is missing 3 and 4)

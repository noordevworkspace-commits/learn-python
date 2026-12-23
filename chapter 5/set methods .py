s = { 2 , 5 , 5 , 6 , 6, "noor"}

print (s , type(s))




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
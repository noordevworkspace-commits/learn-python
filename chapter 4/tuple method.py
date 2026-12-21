# TUPLE METHODS & OPERATIONS
# Remember: Tuples are IMMUTABLE, so they only have 2 methods (.count and .index).

a = (2 , 3 , 4 , "Noor" , False , 6.5 , "Hi" )


no = a.count(4)

print(no)







a = (2, 3, 4, "Noor", False, 6.5, "Hi")

# 1. count(value) -> Counts how many times a specific value appears in the tuple
no = a.count(4)
print(no)                # Output: 1

# 2. index(value) -> Finds the FIRST index position where a value appears
idx = a.index("Noor")
print(idx)               # Output: 3

# --- OTHER USEFUL TUPLE OPERATIONS ---

# 3. len() -> Total number of items in 'a'
print(len(a))            # Output: 7

# 4. 'in' keyword -> Checks if a value exists inside 'a' (True or False)
print("Hi" in a)         # Output: True

# 5. Concatenation (+) -> Joins two tuples together into a new tuple
t1 = (1, 2)
t2 = (3, 4)
print(t1 + t2)           # Output: (1, 2, 3, 4)



# CHAPTER 4 PRACTICE PROBLEMS 

# TUPLE PRACTICE PROBLEMS (Tuples Only!)

# 1. Create a tuple named 'colors' with 4 color strings of your choice, and print the tuple and its total length using len().
colors = ("Red", "Blue", "Yellow", "Green")
print(colors)
print(len(colors))



# 2. Given the tuple below, count how many times 7 appears using .count() and print the result.
scores = (7, 10, 7, 8, 9, 7, 6)

p = scores.count(7)


print(p)



# 3. Using the same 'scores' tuple above, find the index position of 9 using .index() and print it.


l = scores.index(9)

print(l)


# 4. Check whether "Python" exists inside the tuple below using the 'in' keyword and print the result (True/False).
languages = ("C", "Java", "Python", "C++")


print ( "Python"  in  languages)

# 5. Join the two tuples below into a new tuple named 'combined' using +, and print 'combined'.
part1 = ("Dhaka", "Chattogram")
part2 = ("Sylhet", "Rajshahi")

print (part1 + part2)
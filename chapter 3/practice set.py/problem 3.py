# Write a program to detect double space in a string.
# Put a double space ("  ") using the spacebar twice (not \t)
name = "Abdullah noor is a very  good boy"

# .find("  ") searches for two spaces in a row and returns the index number
print(name.find("  "))  # Output: 23

# 2nd q

message = "Welcome to Python  programming!"

# Write your .find() code below:

print (message.find ("  "))


# 3rd q



note = "Learning   Python  is   fun!"

# 1. Print the index of a double space ("  "):

# 2. Print the index of a triple space ("   "):

print(note.find("  "), note.find ("   "))


# 4th q


city = "I live   in Chattogram,   Bangladesh."

# 1. Print the index of "Chattogram":

# 2. Print the index of "Dhaka":

print (city.find ("  ") , city.find("   "))
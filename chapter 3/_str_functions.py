name = "Abdullah"

# 1. len() counts the total number of characters in "Abdullah"
print(len(name))  # Output: 8

# 2. endswith() checks if the string ends with the given text (True or False)
print(name.endswith("lah"))  # Output: True (it ends with "lah", not "rry")

# 3. startswith() checks if the string starts with the given text (case-sensitive!)
print(name.startswith("Ab"))  # Output: True ("ab" lowercase would be False)

# 4. capitalize() makes ONLY the very first letter uppercase
print(name.capitalize())  # Output: Abdullah




# 5. lower() converts all letters to lowercase
print(name.lower())  # Output: abdullah

# 6. upper() converts all letters to UPPERCASE
print(name.upper())  # Output: ABDULLAH

# 7. count() counts how many times a letter or word appears
print(name.count("l"))  # Output: 2

# 8. find() finds the index position of the first match (-1 if not found)
print(name.find("d"))  # Output: 2

# 9. replace() swaps old text with new text
print(name.replace("Abdullah", "Noor"))  # Output: Noor
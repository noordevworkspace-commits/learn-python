# DICTIONARY PRACTICE PROBLEMS (Write your code under each prompt!)

# Starting dictionary:
students = {
    "Noor": 95,
    "Rohan": 78,
    "Sara": 88
}

# 1. Print all the keys of 'students' using .keys(), and all the values using .values().

print (students.keys())


# 2. Use .update() to change "Rohan"'s mark to 85 AND add a new student "Ayan" with mark 91, then print 'students'.


students.update({"Rohan" : "85"   , "Ayan" : 91})


print (students)

# 3. Safely look up "Kabir" using .get() and print the result (so it prints None instead of crashing).

print (students.get ("Kabir"))

# 4. Remove "Sara" from 'students' using .pop(), store her mark in a variable, and print both the removed mark and 'students'.


students.pop("Sara")

print(students)

# 5. Remove the last item from 'students' using .popitem(), and print the updated 'students' dictionary.

last_person = students.popitem()

print(last_person)


print(students)
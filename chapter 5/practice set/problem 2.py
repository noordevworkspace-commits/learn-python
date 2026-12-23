# 2. Write a program to input eight numbers from the user and display all the unique
#    numbers (once).
s = set()

# Repeat this pair 8 times (get input -> immediately add int(n) to s):
n = input("Enter number : ")
s.add(int(n))
n = input("Enter number : ")
s.add(int(n))
n = input("Enter number : ")
s.add(int(n))
n = input("Enter number : ")
s.add(int(n))
n = input("Enter number : ")
s.add(int(n))
n = input("Enter number : ")
s.add(int(n))
n = input("Enter number : ")
s.add(int(n))

# ... do the same for numbers 2 through 8 ...

# Print the set 's' (NOT 'n') at the very end!
print(s)

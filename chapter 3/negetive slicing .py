# Negative slicing: counting backward from the end of a string (-1 is the last letter)
a = "noordev"

# Negative index reference:
#  n   o   o   r   d   e   v
# -7  -6  -5  -4  -3  -2  -1

print(a[-3:])    # Output: dev (starts at -3 'd' and goes to the end)
print(a[-7:-4])  # Output: noo (starts at -7 'n', stops before -4 'r')
print(a[-4:-1])  # Output: rde (starts at -4 'r', stops before -1 'v')
print(a[:-1])    # Output: noorde (everything except the last character)
print(a[::-1])   # Output: vedroon (shortcut to reverse the entire string)



b="0123456789"
print (b[1:7:3])






print(b[1:10:3])




# 1. UNION -> Combines ALL unique items from BOTH sets (duplicates appear only once)




s1 = {1, 45, 6, 78}
s2 = {7, 8, 1, 78}


#    Method: s1.union(s2) 


print (s1.union(s2))





# 2. INTERSECTION -> Keeps ONLY the common items that exist in BOTH sets



print (s1.intersection(s2))


print (s2.intersection(s1))





# 3. DIFFERENCE -> Keeps items in the FIRST set that are NOT in the second set
#    Method: s1.difference(s2)  




print(s1.difference(s2))     # Output: {45, 6}  (in s1, not in s2)
print(s2.difference(s1))     # Output: {8, 7}   (in s2, not in s1)
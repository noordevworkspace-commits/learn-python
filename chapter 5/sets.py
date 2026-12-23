# CHAPTER 5 - PART 2: SETS
# Sets store unique items inside curly braces { }
# Key rules:
#   - Unordered (order does NOT matter, so you CANNOT access items by index like s[0])
#   - Unindexed (cannot index or slice)
#   - Mutable (you can add or remove items, though the items inside must be immutable)


s =  { 1 , 2 , 6}

print (type (s))

empty_set = set ()    # dont use { } making empty set  it will create emty dictionary 

print (type ( empty_set ))





#   - No duplicate values (duplicates are automatically removed!)



s =  {  1 ,65, 34 , 3, 4, 5 ,5 }  


print (  s )    #  duplicates are automatically removed   


 

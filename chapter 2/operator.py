# operator in python is a symbol that performs a specific operation on one or more operands. There are different types of operators in python like arithmetic operators, comparison operators, logical operators, assignment operators, etc. EXAMPLE: + (addition), - (subtraction), * (multiplication), / (division), % (modulus), == (equal to), != (not equal to), > (greater than), < (less than), >= (greater than or equal to), <= (less than or equal to), and, or, not, = (assignment), += (add and assign), -= (subtract and assign), *= (multiply and assign), /= (divide and assign) etc.

# arithmetic operator
# + = addition, - = subtraction, * = multiplication, / = division, % = modulus, ** = exponentiation , // = floor division


# example 


a= 10
b= 3
c= a + b
print(c) # output: 13












# assinment operator
# = = assign, += = add and assign, -= = subtract and assign, *= =

a= 5-2 # assign 5-2 to a
print (a) # output: 3
b= 5


b+= 5
# says that increase the value of b by 2 and assign it to b .

print (b) # output: 7



c=20

c-= 10 
# says that decrease the value of c by 10 and assign it to c .
print (c) # output: 10




# multiply and assign, /= = divide and assign, %= = modulus and assign, **= = exponentiation and assign, //= = floor division and assign


# assign means to give a value to a variable. For example, if we write a = 5, it means we are assigning the value 5 to the variable a. The variable a can now be used to store and manipulate data in our program.





# comparison operator

# == = equal to, != = not equal to, > = greater than, < = less than, >= = greater than or equal to, <= = less than or equal to


g= 5<10
print(g) # output: True 


J= 5>10
print(J) # output: False


I= 5==5
print(I) # output: True

J= 5!=5
print(J) # output: False

H= 5>=5
print(H) # output: True


Y= 5<=5
print(Y) # output: True 














# logical operator

#and or 

e = True or False 

print(e)

# Logical 'or' operator: returns True if at least one condition is True
# e = True or False
# print(e)  # Output: True








# Truth table for logical 'or' operator:
# True or True   -> True
# True or False  -> True
# False or True  -> True
# False or False -> False
# e = True or False
# print(e)


# truth table

# ==========================================
#      PYTHON LOGICAL OPERATORS GUIDE
# ==========================================
# Note: Boolean values in Python MUST be capitalized: True / False


# ------------------------------------------
# 1. AND OPERATOR (and)
# ------------------------------------------
# Rule: Returns True ONLY if BOTH conditions are True.
#
# Truth Table:
# True and True   -> True
# True and False  -> False
# False and True  -> False
# False and False -> False

# Example: Entering a club requires BOTH being 18+ AND having an ID.
age = 20
has_id = True
can_enter = (age >= 18) and has_id
print("AND Example:", can_enter)  # Output: True















# ------------------------------------------
# 2. OR OPERATOR (or)
# ------------------------------------------
# Rule: Returns True if AT LEAST ONE condition is True.
#
# Truth Table:
# True or True    -> True
# True or False   -> True
# False or True   -> True
# False or False  -> False

have_money = True
shop_is_open = False

# Can you buy a snack? You need BOTH money AND an open shop.
can_buy = have_money and shop_is_open
print(can_buy)  # Output: False







# ------------------------------------------
# 3. NOT OPERATOR (not)
# ------------------------------------------
# Rule: Reverses the result (True becomes False, False becomes True).
#
# Truth Table:
# not True        -> False
# not False       -> True

# Example: You can go outside if it is NOT raining.
is_raining = False
go_outside = not is_raining
print("NOT Example:", go_outside) # Output: True


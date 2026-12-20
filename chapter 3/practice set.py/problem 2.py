# # Write a program to fill in a letter template given below with name and date.
letter = '''
       Dear <|Name|>,
       You are selected!
       <|Date|>
         '''

print(letter.replace("<|Name|>", "Noor").replace("<|Date|>", "24 March 2027"))



# 2nd q




ticket = '''
Hello <|Passenger|>,
Your flight from <|From|> to <|To|> is confirmed for <|Date|>.
Have a safe journey!
'''

# Write your .replace() code below:


print(ticket.replace("<|Passenger|>", "Noor").replace("<|From|>", "24 jan").replace("<|To|>", "27 jan").replace("<|Date|>", "20 jan"))




# 3q



id_card = '''
Student Name: <|Student|>
Department: <|Subject|>
Batch Year: <|Year|>
'''

# Write your .replace() code below:

print(id_card.replace("<|Student|>" , "Abdullah noor ").replace("<|Subject|>"  , "CSE").replace("<|Year|>" , "2027"))
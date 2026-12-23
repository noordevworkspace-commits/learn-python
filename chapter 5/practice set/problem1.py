# 1. Write a program to create a dictionary of Hindi words with values as their English
#    translation. Provide user with an option to look it up!



words = {
        
    "madad" : "help" , 

    "kurci" : " chair" , 


    "billi "  : "cat"



}




word = input("your word : ")

#  Look up the user's 'word' inside the 'words' dictionary:
# Dictionary goes OUTSIDE the brackets, user's key goes INSIDE -> words[word]
# (Writing word[words] crashes with a TypeError because 'word' is a string, not a dictionary!)
print (words.get(word))    




  # Tip: Use words.get(word) if you
  #  want None instead of a crash on unknown words



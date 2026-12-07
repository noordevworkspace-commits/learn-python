
# Q1
#lets write  twinkle twinkle little star poem using python code.


print('''Twinkle, twinkle, little star
How I wonder what you are
Up above the world so high
Like a diamond in the sky
Twinkle, twinkle, little star
How I wonder what you are
Up above the world so high
Like a diamond in the sky
Twinkle, twinkle, little star
How I wonder what you are.''')


#printing the poem using triple quotes allows us to preserve the formatting and line breaks of the poem, making it easier to read and maintain. The poem is printed as a single string, with each line separated by a newline character.





# Q2

# Use REPL AND PRINT table of 5 

# use terminal or command prompt to open REPL (Read-Eval-Print Loop) by typing `python` and pressing Enter
# than type 5*1-10 you get asnwer using repl







#REPL (Read-Eval-Print Loop) is an interactive programming environment that allows you to enter and execute code line by line. It provides immediate feedback, making it a useful tool for testing and experimenting with code. In this case, we can use REPL to print the multiplication table of 5 by entering the expressions one by one and observing the results.





# Q3---- INSTALLING EXTERNAL MODULES AND USE IT TO PERFORM SOME AN OPERATIONS  OF YOUR INTEREST



#Lest instal pyttsx3 module using pip and use it to convert text to speech.
# pip install pyttsx3

import pyttsx3
engine = pyttsx3.init()

engine.say("I AM IRON MAN")
engine.runAndWait()
# THIS IS DONE USING USAGE OF PYTTXS3 MODULE WHICH IS AN EXTERNAL MODULE AND WE INSTALLED IT USING PIP. THIS MODULE ALLOWS US TO CONVERT TEXT TO SPEECH IN PYTHON. THE `pyttsx3.init()` FUNCTION INITIALIZES THE TEXT-TO-SPEECH ENGINE, AND THE `engine.say()` FUNCTION QUEUES THE TEXT TO BE SPOKEN. FINALLY, THE `engine.runAndWait()` FUNCTION PROCESSES THE QUEUE AND PRODUCES THE SPEECH OUTPUT.
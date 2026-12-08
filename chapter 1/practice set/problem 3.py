# Q3---- INSTALLING EXTERNAL MODULES AND USE IT TO PERFORM SOME AN OPERATIONS  OF YOUR INTEREST



#Lest instal pyttsx3 module using pip and use it to convert text to speech.
# pip install pyttsx3

import pyttsx3
engine = pyttsx3.init()

engine.say("i am doom and people fear me")
engine.runAndWait()
# THIS IS DONE USING USAGE OF PYTTXS3 MODULE WHICH IS AN EXTERNAL MODULE AND WE INSTALLED IT USING PIP. THIS MODULE ALLOWS US TO CONVERT TEXT TO SPEECH IN PYTHON. THE `pyttsx3.init()` FUNCTION INITIALIZES THE TEXT-TO-SPEECH ENGINE, AND THE `engine.say()` FUNCTION QUEUES THE TEXT TO BE SPOKEN. FINALLY, THE `engine.runAndWait()` FUNCTION PROCESSES THE QUEUE AND PRODUCES THE SPEECH OUTPUT.
# https://pypi.org/project/pyttsx3/ THIS IS THE LINK TO THAT WEB SITE 



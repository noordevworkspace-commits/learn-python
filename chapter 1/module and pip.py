#module and pip


#modules are a way to organize and reuse code in Python. They allow you to break down your code into smaller, manageable pieces, making it easier to maintain and understand. A module can contain functions, classes, and variables that can be imported and used in other Python scripts.

 # in pip install flask  - flask is a module and pip is a package manager that allows you to install and manage Python packages. By running the command `pip install flask`, you can easily add the Flask module to your Python environment, enabling you to build web applications using this powerful framework.

# you can find moudules on the Python Package Index (PyPI) website, which is a repository of software for the Python programming language. You can search for modules, read documentation, and find installation instructions on PyPI.
 # lets make py joke module and install it using pip.

 #pip install pyjokes - pyjokes is a module that provides a collection of programming jokes. By running the command `pip install pyjokes`, you can easily add the pyjokes module to your Python environment, allowing you to access and use the jokes in your Python scripts.
 # import pyjokes 

#using pyjokes module to get a random joke
import pyjokes

#import means bring a module in code so that we can use it.

joke = pyjokes.get_joke()

#joke is a variable and pyjokes.get_joke() is a function that returns a random joke from the pyjokes module.
# pyjokes.get_joke() is a function that returns a random joke from the pyjokes module. The joke is then stored in the variable `joke`, which can be printed or used in your code as needed
#printing the joke,,,,, 


# print ("printing the joke,,,,, ")





# here we are using the print() function to display the joke stored in the variable `joke` on the console. The joke will be printed as a string, allowing you to see the humorous content provided by the pyjokes module.
print(joke)







# ctrl+ / will give you fast comment and uncomment the code in vs code.


# types of modules in python

# external modules - these are modules that are not included in the standard library and need to be installed separately using pip. Examples include Flask, Requests, and NumPy.









#internal modules - these are modules that are included in the standard library and can be used without any additional installation. Examples include os, sys, and math.

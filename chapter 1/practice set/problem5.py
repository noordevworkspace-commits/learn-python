#lebel the program with comments

# importing os moudule fot using os module to get the contents of a directory
import os

# path is a vriable  which will go to the directory and get the contents of that directory using os module.


path = "D:/"


# Get the contents of the directory
contents = os.listdir(path)

# print the contents of the directory using a for loop to iterate through the list of contents and print each item on a new line.
print("Contents of the directory:")



#THIS ONE LINE OF CODE CAN HELP US TO PRINT THE CONTENTS OF A DIRECTORY USING THE OS MODULE IN PYTHON. THE `os.listdir()` FUNCTION RETURNS A LIST OF FILES AND DIRECTORIES IN THE SPECIFIED PATH, AND WE CAN LOOP THROUGH THIS LIST TO PRINT EACH ITEM.
for item in contents:
    print(item)

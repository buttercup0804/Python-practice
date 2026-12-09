
# /////////////// variables and data types in python ////////////////

#variables are labelled box where you can store data 

# here when you want to write type = value 

# name = "John"  # string variable

""" the process of creating variables to store value is called declaration 

    the process of setting its value is called initialization 

"""

# example 

age = 19
print(age)

# here age is a variable and 19 is its value




""" Now lets learn types of different variables in python """

# numeric variable - holds integer and decimal values 

age = 10
temprature = 98.5



# string variables - it prints squences of characters enclosed in single or double quotes 

name = "Devanshi"
message = 'Hello friends'



# boolean variables - it holds value either true or false 

its_day = True
its_night = False


# list variables - it holds multiple values in a single variable

numbers = [1,2,3,4,5]
fruits = ["cherry" , "grapes" , "strawberry"]


# tuple variables - it holds multiple values in a single variable and its immuatble means it cannot be changed

cordinates = (10,20)


# Dictionary variables - it holds key value pairs in a single variable

fruit = { 'name' : 'mango' , 'color ' : 'yellow' , 'price' : 50 }


# set variables - it holds multiple values in a single variable but it does not allow duplicate values

unique_numbers = {1,2,3,4,5}

# none variable

empty_variable = None


#--------------------------------------------------------------------------------------------------------------------------


# problem 01 : create student course tracker using variables 

#string 
student_name = "Alice"  
#numeric int
student_age = 20
#numeric float
student_gpa = 3.8
#boolean
is_enrolled = True
is_transfer_student = False
#list
selected_subjects = ["Math", "Science", "History"]
#tuple
student_id = (12345, "A")
#dictionary
class_info = { 'grade' : 12 , 'section' : 'B' , 'teacher' : 'Mr. Smith' }
#set variable
activities = {"Basketball", "Debate Club", "Chess Club"}
#none variable
graduation_date = None

print(student_name)
print(student_age)
print(student_gpa)
print(is_enrolled)
print(selected_subjects)
print(student_id)
print(class_info)
print(activities)
print(graduation_date)

#-----------------------------------------------------------------------------------------------------------------------------------------------------------

# Properties of variables

""" we learned that variable is lablled box which can store many different types of values 
 you can also change the value of variable in your code 
 
"""

# example 

# updating the value of variable

color = "aqua"
print(color)  # Output: aqua

color = "blue"
print(color)  # Output: blue



#------------------------------------------------------------------------------------------------------------------------------------------------------------

# problem 02 : finding area of circle using variables (float datatype)

"""

Task
Write a program which does the following:

Find the area of a circle whose radius is 8.9. Take pi = 3.14
Declare variables radius , pi and area and assign the relevant values to them
Output the area, you don't need to output any other text.
Note: Formula for the area of a circle is 
area = pi * radius * radius


"""

# solution

radius = 8.9
pi = 3.14
area_of_circle = pi * radius * radius
print(area_of_circle)


#-------------------------------------------------------------------------------------------------------------------------------------------------------------



#problem 03 : string datatype 

"""
Task

Write a program which does the following

Declare two variables a and b
Assign Learning to a and is fun! to b
Using the concepts we learned previously, 
display the sentence "Learning is fun!" using variables a and b in a single line

"""
a = "Learning"
b = "is fun!" 
print(a , b)  # Output: Learning is fun!



#--------------------------------------------------------------------------------------------------------------------------------------------------------------

# problem 04 : boolean datatype

"""

Task
Write a program which does the following

Declare two variables x and y
Assign the value True to x and the value False to y
Output x and y space separated on a single line

"""

x = True
y = False
print(x, y)


# cost of painting 

""" write a program which does this following 
find the area of square of side 14cm 
also , find the cost of painting the square if the paint costs is 7 $ per cm^2
initialize the following variables in your program and use them in the computation 

s to store the length of the square 
area to store the area of the square
cost to store the cost of painting 
output area and cost to the console on seperate lines 

"""
s = 14
cost_per_cm2 = 7 
area_of_square = s*s
print("Area of square =", area_of_square)
print("Total Cost =", cost_per_cm2 * area_of_square) # i did right logic but variable names thing were 


# Initialize the variables as requested
s = 14

area = s * s
cost = area * 7

# Output area and cost on separate lines
print(area)
print(cost)

#------------------------------------------------------------------------------------------------------------------------------------------------------------------------

# Negative numbers 

"""
write a program which does the following 

display the sum and product of 2 integers : -50 & 40 
initialize the following variables in your program and use them in computation 
variable a and assign it the value -50
variable b assign it the value 40 
variables total and product -assign the relevant values to them 



"""

a = -50
b = 40 
total = a + b 
product = a * b 
print ( total , product )


# This is my first path in python for cybersecurity. Firstly i had to understand the basic syntax of python
# variable: is a box/container that stores information.
# we create a variable using the assisgment operator (=)

# Rules to follow when creating a variable:

# a. variable can not be created starting with a number

# b. variables cannot be created using spaces or caught having spaces rather we use an under score (_)

# c. variables are case sensitive

# d. we do not use special characters when creating a variable e.g the example of no.5 when i did my@name, it 
# gave out an error message. special charaters like @,#,$,% etc

# e. we don't use key *reserve words to create a variable e.g if, else,elif, for,while ..etc

# Data types in Python

# 1.Integar: they are whole numbers

# 2.String: they are texts

# 3.floats: are decimal numbers

# 3.Boolen: deals with condition true or false


number = 5
print(number)
number1 = 32
print(number1)

my_name = "Blessing"
print(my_name)

My_name = "Onyinye"
print(My_name)
my@name = "Blessing"
print(my@name)
number2 = 50
type(number2)


cat = 'lucy'
type(cat)
height = 6.4
type(height)
is_Blessing_a_male = False
type(is_Blessing_a_male)

information ="""
personal information
Name: Joy
Age: 16
Nationality: Nigerian
Occupation: Student
"""
print(information)
# string formatting --> Injecting variables into string
#2 types of string formatting:
# Format method
# F- string method

# Format method 
Name = "Blessing"
State = "Anambra" 

statement = "My name is {Name} and i am from {State} state"
print(statement.format(Name=Name,State=State))

# F-string method
action = "going"
place = "school"

sentence = f"i am {action} to {place}"
print(sentence)

print(f"my name is {Name} and i am from {State}state")

# STRING CONCATENATION
# this is used to joing two or more strings together
print("Hello" + "World")
print("Hello" + " " + "World")
print("Hello", "World")
print("Hello","World")

#String and variable
#this is simply joining a string and variable
explore = "laptop"
print("i have a" , explore)

explore = "pc"
explore1 = "phone"
print("i have a", explore, "and a", explore1, "that my sister go me for my birthday")

#variable and variable
protocol = "https"
domain = "apple.com"

url = protocol + "://" + domain
print(url)
ip = "192.148.2.1"
port = "22"
target = ip + ":" + port
print(target)

type(port)
info = "coding is fun"
info1 = "HAPPY WEDNESDAY"
print(info.upper()) #--->uppercase
print(info1.lower()) #--->lowercase
print(info1.capitalize()) #----> First letter uppercase
print(info.title()) #---> first letter of each word uppercase
print(info.split()) #----> splits each word
print(info.strip()) #--> Removes unecessary spaces
print(info1.replace("WEDNESDAY", "THURSDAY"))
print(info1.replace("HAPPY", "SAD"))


# my c

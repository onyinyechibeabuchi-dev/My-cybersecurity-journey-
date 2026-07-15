# conditional statements are certain keywords we use to write a program(if, elif, and else) 
# if statement
x = 30
if x > 20:
    print("x is greater than 20")

    print()

    # Elif statement
    if x > 40:
       print("x is greater")
    elif x < 40:
        print("x is less")

    print()

    # else statement; prints the opposite if it doesn't meet any of the conditions
    if x > 40:
        print("x is greater")
    elif x == 40:
        print("x is equal to 40")
    else:
        print("it's none of the above")

    print()

    # pin = 2345
    # pinn = int(input("Enter your transaction pin: "))

    # if pinn == pin:
    #     print("Access Granted")
    # else:
    #     print("Incorect pin")

    # print()

    #==============================================
    #module is a file containing python codes
    #math module
    # from math import pi
    # print(pi)

    import math
    print(dir(math))

    print(f"pi--> {math.pi}")
    print(math.sqrt(100))
    print(math.floor(4.9))
    print(math.ceil(4.9))
    print(math.pow(2, 10))

    radius = 7
    area = math.pi * math.pow(radius, 2)
    print(f"Area: {area}")

    print()


    #hashlib
    import hashlib
    print(dir(hashlib))
    hash1 = hashlib.sha512("car".encode()).hexdigest()
    hash2 = hashlib.sha256("car".encode()).hexdigest()
    hash3 = hashlib.md5("car".encode()).hexdigest()
    hash4 = hashlib.sha224("car".encode()).hexdigest()
    print(hash1)
    print(hash2)
    print(hash3)
    print(hash4)

    print()

    stored_hash = hashlib.sha256("password123".encode()).hexdigest()
    user_input = input("Enter your password: ")
    user_hash = hashlib.sha256(user_input.encode()).hexdigest()

    if user_hash == stored_hash:
        print("Access Granted: ")
    else:
        print("Access denied")

print()


import socket
ip = socket.gethostbyname("earlycode.net")
print(ip)  

print()

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.settimeout(1)

result = s.connect_ex(("127.0.0.1" , 80))

if result == 0:
    print("port 80 is open")
else:
    print("port 80 is closed")

result = s.connect_ex(("scanme.nmap.org" , 80))

if result == 0:
     print("port 80 is open")
else:
    print("port 80 is closed")

    s.close()

print()

import random
selection = ['rock', 'paper', 'scissor' ]
computer = random.choice(selection)
user = input("Enter your selection")
if user not in selection:
    print("invalid selection")
elif user == "rock" and computer == "scissor" :
    print("you won, computer chose", computer)
elif user == "paper" and computer == "rock" :
    print("you won, computer chose", computer)
elif user == "scissor" and computer == "paper" :
    print("you uwon, computer chose", computer)
else:
    print("you lost. computer chose", computer)









    
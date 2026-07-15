#LOOPS
#Loops enables a programmer to perfom repeated actions.

word = "HelloWorld"
print(word[0])
print(word[1])
print(word[2])
print(word[3])
print(word[4])
print(word[5])
print(word[6])
print(word[7])
print(word[8])
print(word[9])
# for loops 
for letter in word:
    print(letter)
colors = ["blue", "green", "black", "white", "yellow", "grey"]
for color in colors:
    print(color)
for i in range(11):
    print("cybersecurity")
for r in range(12):
    print(f"{r} * 5000 = {r * 50000}")
import hashlib 
name = "Onyii"
password = "0123"
age = 15
is_account_active = True

print(f"username: {name}")
print(f"password: {password}")
print(f"age: {Age}")
print(is_account_active)
hashed_password = hashlib.sha512(password.encode()).hexdigest()
print(hashed_password)

print(f"Username: {username}, Age: {age}, Account Active:{is_account_active}")



colors = ["blue", "green", "black", "white", "yellow", "grey"]

for item in colors:
    print(item, "is beautiful")
#student average calculator

students = int(input('Enter number for students: '))
total = 0
scores = []

for i in range(students):
    score = float(input("Enter score: "))
    scores.append(score)
    total += score

average = total/students

print("Average score", average)
for s in scores:
    print(s)
#While loop: 
# runs when the condition is true and stops when the condition is met

count = 0
while count <= 10:
    print(count)
    count += 1
# Battery warning

battery = 0
while battery <= 15:
    print("battery low 🪫", battery)
    battery += 1
#password checker
password = "Password123"
attempt_left = 3
user_input = ''

while user_input != password and attempt_left > 0:
    user_input = input("Enter your password: ")
    attempt_left -= 1

    if user_input == password:
        print("Access Granted")
    elif attempt_left > 0:
        print(f"Wrong Password! You have {attempt_left} attempt left")
    else:
        print("Access Denied! You have been locked out")



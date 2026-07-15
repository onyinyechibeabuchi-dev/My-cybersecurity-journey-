# Rock paper scissors game
import random
selection = ['Rock', 'Paper', 'Scissors']
user_score = 0
computer_score = 0


while True:
    computer = random.choice(selection)
    user_input = input("Enter your selection: ").capitalize().strip()
    if user_input == "Exit" :
        print("Thanks for playing goodbye")
        print(f"User Score: {user_score} vs Computer Score: {computer_score}")
        break
    elif user_input not in selection:
        
        print("Invalid input")
    elif user_input == computer:
        print("it is a tie")
        user_score += 1
        computer_score += 1
    elif (user_input == 'Rock' and computer == 'Scissors') or \
         (user_input == 'Paper' and computer == 'Rock') or \
         (user_input == 'Scissors' and computer == 'Paper'):
         print("You won, computer chose", computer)
         user_score += 2

    else:
        print("You lost,computer chose", computer)
        computer_score += 2
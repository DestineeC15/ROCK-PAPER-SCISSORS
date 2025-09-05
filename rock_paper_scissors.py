# asks us to choose rock paper or scissors 
# anything else is an invalid choice
# says what we chose 
# says what the computer chose
# tells us who wins
# asks if we want to continue playing after 
# yes or no, anything else is an invalid chose
# if no, then thank you for playing message  

import random

# creating a recursive function

def play():

    user_choice = input("Please choose either rock or paper or scissors!").lower()
    if user_choice not in ["rock","paper","scissors"]:
        print("Invalid choice! Please try again!")
        play()
        return
    else:
        print(f"You chose {user_choice}")
    
    
    comp_choice = random.choice(('rock','paper','scissors'))
    print(f"Computer chose {comp_choice}")
    if (user_choice == "rock" and comp_choice == "paper") or (user_choice == "scissors" and comp_choice == "rock") or (user_choice == "paper" and comp_choice == "scissors"):
        print("The computer wins")
    elif user_choice == comp_choice:
        print("It's a draw!")
    else:
        print("You win!")
   
    
    while True:
        play_again = input("Would you like to continue playing? (yes/no)").lower()
        if play_again == "yes":
            play()
            return          # this stops the rest of the function from continuing
        elif play_again == "no":
            print("Thanks for playing!")
            break
        else:
            print("Invalid choice!")

play()
    

    

     





import random
emojis_map={"rock":"🗻","paper":"📄","scissors":"✂"}
def greet():
    name=input("Enter your name :")
    print(f"Hello {name} , Welcome to Rock Paper Scissors Game")


def start():
    response=input("Do you want to play? (yes/no)").lower()
    if response=="yes":
        print("Let's play Rock Paper Scissors!")
        return True
    else:
        print("Okay, maybe next time!")
        return False
        
        
    
def get_computer_choice():
    choices = list(emojis_map.keys())
    return random.choice(choices)


def get_user_choice():
    while True:
        user_choice = input("Enter your choice (rock/paper/scissors): ").lower()
        if user_choice in ["rock", "paper", "scissors"]:
            return user_choice
        else:
            print("invalid choice")


def display_choice(user_choice,computer_choice):
    print(f"you chose {emojis_map[user_choice]}, computer chose {emojis_map[computer_choice]}")
    
    
    
def determine_winner(user_choice, computer_choice):
    if user_choice!=computer_choice:
                if user_choice=="rock"and computer_choice=="scissors":
                    print("rock smashes scissors, you win!")
                elif user_choice=="paper" and computer_choice=="rock":
                    print("paper covers rock, you win!")
                elif user_choice=="scissors" and computer_choice=="paper":
                    print("scissors cuts paper, you win!")
                elif user_choice=="rock" and computer_choice=="paper":
                    print("paper covers rock, you lose!")
                elif user_choice=="scissors"and computer_choice=="rock":
                    print("rock smashes scissors, you lose!")
                elif user_choice=="paper" and computer_choice=="scissors":
                    print("scissors cuts paper, you lose!")
    else:
        print("it's a tie!")
        
        
        
def play_again():
    response = input("Do you want to play again? (yes/no): ").lower()
    return response=="yes"
    
    
    
              
def play():
    greet()
    if not start():
        return
    while True:
        user_choice=get_user_choice()
        computer_choice =get_computer_choice()
        display_choice(user_choice,computer_choice)
        determine_winner(user_choice,computer_choice)
        if not play_again():
            print("Bye👋,Thanks for playing!")
            break
            
            
play()
        
        
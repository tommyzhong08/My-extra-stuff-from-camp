import random

ComputerChoice = "rock"

RandomNumber = random.randint(1,3)

if (RandomNumber == 1):
    ComputerChoice = "rock"
if (RandomNumber == 2):
    ComputerChoice = "paper"
if (RandomNumber == 3):
    ComputerChoice = "Scissor"

def PlayerChoice():
    while True:
        choice = input("Enter your choice (rock, paper, scissors): ").lower()
        if choice in ["rock", "paper", "scissors"]:
            return choice
        else:
            print("Invalid input. Please choose rock, paper, or scissors.")

def determine_winner(user, computer):
    if user == computer:
        return "It's a tie!🪢🪢🪢"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "You win!🎉🎉🎉"
    else:
        return "Computer wins!🤖🤖🤖"

def play_game():
    print("Welcome to Rock-Paper-Scissors!")
    while True:
        user_choice = PlayerChoice()
        computer_choice = ComputerChoice()
        print(f"You chose: {PlayerChoice}")
        print(f"Computer chose: {ComputerChoice}")
        result = determine_winner(PlayerChoice, ComputerChoice)
        print(result)

        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again != "yes":
            print("Thanks for playing! Goodbye.")
            break

if __name__ == "__main__":
    play_game()
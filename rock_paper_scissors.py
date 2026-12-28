import random


choices = ["rock","paper","scissors"]

while True:
    user = input("Enter your choice(rock/paper/scissors or 'q' to quit)\n").strip().lower()

    if user == 'q':
        print("Game Over")
        break

    elif user not in choices :
        print("Invalid Choice please choose b/w rock,paper and scissors\n")
        continue

    computer = random.choice(choices)
    print(f"Computer Choice {computer}")

    if user == computer:
        
        print("Outcome = Tie\n")
    elif (
        (user == "rock" and computer == "paper") or
        (user == "paper" and computer == "scissors")or
        (user == "scissors" and computer == "rock")
    ):
        print("Outcome = You Lose\n")
    else:
        print("Outcome = You Win\n")
    

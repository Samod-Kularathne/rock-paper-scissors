import random

computer_wins = 0
player_wins = 0

options = ["rock", "paper", "scissors"]

while True:
    user_input = input("Rock, Paper, Scissors or q to quit? ").lower()
    if user_input == "q":
        break

    if user_input not in options:
        continue

    random_number = random.randint(0, 2)
# 0 - rock
# 1 - paper
# 2 - scissors
    computer_pick = options[random_number]
    print("Computer picked", computer_pick + ".")

    if user_input == "rock" and computer_pick == "scissors":
        print("You win!")
        player_wins += 1
        continue
    elif user_input == "paper" and computer_pick == "rock":
        print("You win!")
        player_wins += 1
        continue
    elif user_input == "scissors" and computer_pick == "paper":
        print("You win!")
        player_wins += 1
        continue
    elif user_input == computer_pick:
        print("Draw!")
        computer_wins += 1
        continue
    else:
        print("You lose!")
        computer_wins += 1
        continue

print("You won", player_wins, "times.")
print("The computer won", computer_wins, "times.")
print("Goodbye!")

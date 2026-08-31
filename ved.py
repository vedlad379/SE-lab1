import random

choices = ["rock", "paper", "scissors"]

print("🎮 Rock Paper Scissors!")
print("Type rock, paper, or scissors.")
print("Type quit to stop.\n")

while True:
    player = input("Your choice: ").lower()

    if player == "quit":
        print("Thanks for playing! 👋")
        break

    if player not in choices:
        print("❌ Please choose rock, paper, or scissors.\n")
        continue

    computer = random.choice(choices)

    print("You chose:", player)
    print("Computer chose:", computer)

    if player == computer:
        print("🤝 It's a tie!")
    elif (
        (player == "rock" and computer == "scissors")
        or (player == "paper" and computer == "rock")
        or (player == "scissors" and computer == "paper")
    ):
        print("🎉 You win!")
    else:
        print("😢 You lose!")

    print()

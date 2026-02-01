from random import randint

print("Input Rock, Paper, Scissors")
player = input()
computer = randint(0,2)

print("___")
print("Player Selected: ", player)
print("Computer Selected: ", computer)
print("___")

if computer == 0:
    computer = "Rock"
if computer == 1:
    computer = "Paper"
if computer == 2:
    computer = "Scissors"

if player == computer:
    print("Draw")
else:
    if player == "Scissors":
        if computer == "Paper":
            print("You Lose")
        else:
            print("You Win")

    elif player == "Paper":
        if computer == "Scissors":
            print("You Lose")
        else:
            print("You Win")

    elif player == "Rock":
        if computer == "Paper":
            print("You Lose")
        else:
            print("You Win")

    else:
        print("Wrong. Select again!")



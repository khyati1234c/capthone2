import random
print("welcome to rock paper scissors game")
while True:

    user=input("enter your choice(rock paper or scissor) ").lower()
    computer=random.choice(["rock","paper","scissor"])
    if user==computer:
        print("your choice ",user)
        print("computer choice ",computer)
        print("it's a tie")
        break
    elif user=="rock" and computer=="scissor":
        print("your choice ",user)
        print("computer choice ",computer)
        print("you win because rock crushes the scissor")
    elif user=="scissor" and computer=="paper":
        print("your choice ",user)
        print("computer choice ",computer)
        print("you win because scissors cuts the paper")
    elif user=="paper" and computer=="rock":
        print("your choice ",user)
        print("computer choice ",computer)
        print("you win because paper covers the rock")
    else:
        print("your choice ",user)
        print("computer choice ",computer)
        print("you lost")
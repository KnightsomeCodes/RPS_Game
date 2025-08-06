import random


logic = {"r": -1,"R": -1, "rock": -1, "p": 0, "P": 0,"paper": 0, "s": 1,"S": 1, "scissor": 1}
reverselogic = {-1:"Rock",0:"Paper",1:"Scissor"}


while True:
    computer = random.choice([-1, 0, 1])

    print("Hey there!\nIt's a Rock,paper and scissor game\nType 'q' anytime to quit")


    user = input("Enter your choice...").lower()


    if user == 'q':
        print("Thanks for playing~")
        break


    if user not in logic:
        print("Invalid choice! Please try again.\n")
        continue


    userinput = logic[user]


    print(f"You chose {reverselogic[userinput]}\nComputer chose {reverselogic[computer]}")


    if computer == userinput:
            print("It's a draw")
    elif (computer == -1 and userinput == 0) or \
            (computer == 0 and userinput == 1) or \
            (computer == 1 and userinput == -1):
            print("You win!")
    else:
            print("You lose!")


    input("\nPress Enter to play again")
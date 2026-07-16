print("===================================")
print("        CHOOSE YOUR PATH")
print("===================================")

name = input("Enter your name: ")

print("\nWelcome,", name)
print("You are lost in a forest.")
print("Your goal is to find the treasure.\n")

choice1 = input("You reach a crossroads. Go left or right? ").lower()

if choice1 == "left":
    print("\nYou walk deeper into the forest.")
    choice2 = input("You find a river. Swim or build a raft? ").lower()

    if choice2 == "swim":
        print("\nThe current is too strong.")
        print("Game Over")

    elif choice2 == "build a raft":
        print("\nYou cross the river safely.")
        choice3 = input("You see a cave. Enter or ignore? ").lower()

        if choice3 == "enter":
            print("\nYou find a treasure chest.")
            print("You Win")

        elif choice3 == "ignore":
            print("\nYou leave the area and get lost.")
            print("Game Over")

        else:
            print("\nInvalid choice.")
            print("Game Over")

    else:
        print("\nInvalid choice.")
        print("Game Over")

elif choice1 == "right":
    print("\nYou see a wolf.")
    choice2 = input("Fight or run? ").lower()

    if choice2 == "fight":
        print("\nThe wolf defeats you.")
        print("Game Over")

    elif choice2 == "run":
        print("\nYou escape.")
        choice3 = input("You find a bridge. Cross or turn back? ").lower()

        if choice3 == "cross":
            print("\nYou safely reach the other side and find the treasure.")
            print("You Win")

        elif choice3 == "turn back":
            print("\nYou get lost in the forest.")
            print("Game Over")

        else:
            print("\nInvalid choice.")
            print("Game Over")

    else:
        print("\nInvalid choice.")
        print("Game Over")

else:
    print("\nInvalid choice.")

print("\nThanks for playing.")

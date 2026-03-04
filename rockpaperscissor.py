import random

fullname = {"r": "rock", "p": "paper", "s": "scissors"}
choices = ["r", "p", "s"]


def get_user_choice():
    while True:
        choice = input("Enter your choice (r, p, s): ").lower()
        if choice not in choices:
            print("Invalid choice. Please try again.\n")
            continue
        else:
            return choice


def display_choices(choice, computer_choice):

    print(
        f"you chose {fullname[choice]}, computer chose {fullname[computer_choice]}")


def winning_conditions(choice, computer_choice):
    if choice == computer_choice:
        print("It's a tie!\n")

    elif (
        (choice == "r" and computer_choice == "s") or
        (choice == "p" and computer_choice == "r") or
        (choice == "s" and computer_choice == "p")
    ):
        print("You win!\n")

    else:
        print("Computer wins!\n")


def play_again():
    while True:
        if input("Play again? (y/n): ").lower() != "y":
            print("Thanks for playing!")
            break


def play_game():
    while True:

        choice = get_user_choice()

        computer_choice = random.choice(choices)

        display_choices(choice, computer_choice)
        winning_conditions(choice, computer_choice)

        if input("Play again? (y/n): ").lower() != "y":
            print("Thanks for playing!")
            break


play_game()

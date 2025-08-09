import random
def user_input():
    print("Welcome to the Pig Game")
    print("1. Start Game")
    print("2. Exit")
    return int(input("Enter your choice (1/2): "))

def roll_dice():
    return random.randint(1, 6)

def play_game():
    score = 0
    while True:
        print(f"Your score: {score}")
        choice = user_input()
        if choice == 1:
            dice1 = roll_dice()
            dice2 = roll_dice()
            score += dice1 + dice2
        if dice1 == 1 or dice2 == 1:
            print("You rolled a 1! Your score resets to 0.")
            score = 0
            print(f"You rolled {dice1} and {dice2}")
        elif choice == 2:
            print("Thanks for playing!")
            break
play_game()

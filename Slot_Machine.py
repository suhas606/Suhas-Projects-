def welcome():
    print("Welcome to the Slot Machine Game!")
    print("Try your luck and see if you can win big!")
    print("Good luck!\n")

def machine():
    import random
    symbols = ["🍒", "🍋", "🍊", "🍉", "🍇", "🔔", "⭐"]
    return [random.choice(symbols) for _ in range(3)]

def user_input():
    amount = int(input("Enter the amount of coins you want to play with: "))
    bet = int(input("Enter the amount of coins you want to bet: "))
    return amount, bet

def gamble(amount, bet):
    if bet > amount:
        print("Insufficient funds. Please try again.")
        return amount, 0
    reel = machine()
    print("Spinning:", " ".join(reel))
    if reel[0] == reel[1] == reel[2]:
        win = bet * 10
        print("Jackpot! You win", win, "coins!")
        amount += win
    elif reel[0] == reel[1] or reel[1] == reel[2] or reel[0] == reel[2]:
        win = bet * 2
        print("Nice! You win", win, "coins!")
        amount += win
    else:
        print("No win. You lose", bet, "coins.")
        amount -= bet
    return amount, bet

def play_game():
    welcome()
    amount, bet = user_input()
    amount, _ = gamble(amount, bet)
    print(f"You now have {amount} coins!")

play_game()
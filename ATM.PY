def get_user_input():
    print("Welcome to the ATM")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")
    return int(input("Enter your choice (1/2/3/4): "))

def check_balance(balance):
    print(f"Your current balance is: ${balance}") 

def deposit_money(balance):
    amount = 0
    amount = float(input("Enter the amount to deposit: $"))
    if amount > 0:
        balance += amount
        print(f"${amount} deposited successfully.")
    else:
        print("Invalid deposit amount.")
    return balance   

def withdraw_money(balance):
    amount = 0
    amount = float(input("Enter the amount to withdraw: $"))
    if 0 < amount <= balance:
        balance -= amount
        print(f"${amount} withdrawn successfully.")
    elif amount > balance:
        print("Insufficient funds for this withdrawal.")
    else:
        print("Invalid withdrawal amount.")
    return balance

def exit():
    print("Exiting the ATM. Goodbye!")
    return
def atm():
    balance = 0.0
    while True:
        choice = get_user_input()
        if choice == 1:
            check_balance(balance)
        elif choice == 2:
            balance = deposit_money(balance)
        elif choice == 3:
            balance = withdraw_money(balance)
        elif choice == 4:
            print("Exiting the ATM. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

atm()
def user_input():
    print("Welcome to the password strength checker")
    print("1. Enter your password")
    print("2. Check password strength")
    print("3. Exit")
    return int(input("Enter your choice (1/2/3): "))

def check_password_strength(password):
    if len(password) < 8:
        return "Weak"
    elif len(password) < 12:
        return "Medium"
    else:
        return "Strong"
    
def password_strength():
    while True:
        choice = user_input()
        if choice == 1:
            password = input("Please enter your password: ")
        elif choice == 2:
            if 'password' in locals():
                strength = check_password_strength(password)
                print(f"Your password strength is: {strength}")
            else:
                print("Please enter a password first.")
        elif choice == 3:
            print("Exiting the password strength checker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

password_strength()

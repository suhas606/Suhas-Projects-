import random
while True:
    length = int(input("Enter the length of the password: "))
    characters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+"
    password = "".join(random.choice(characters) for i in range(length))
    choice = input("Do you want canpital letters in your password? (y/n): ")
    if choice == 'y' or choice == 'Y':
        password = "".join(random.choice(characters) for i in range(length))
        print(password)
    else:
        password = "".join(random.choice(characters[:26]) for i in range(length))
        print(password)
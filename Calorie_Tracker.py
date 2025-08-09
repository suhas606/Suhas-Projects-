def user_input():
    print("Welcome to the Calorie Tracker")
    print("1. Add Food Item")
    print("2. View Food Log")
    print("3. Exit")
    return int(input("Enter your choice (1/2/3): "))

def add_food_item(food_log):
    food_item = input("Enter the food item: ")
    calories = float(input(f"Enter the calories for {food_item}: "))
    food_log.append((food_item, calories))
    print(f"{food_item} added with {calories} calories.")

def view_food_log(food_log):
    if not food_log:
        print("No food items logged yet.")
    else:
        print("Food Log:")
        for item, calories in food_log:
            print(f"{item}: {calories} calories")

def calorie_tracker():
    food_log = []
    while True:
        choice = user_input()
        if choice == 1:
            add_food_item(food_log)
        elif choice == 2:
            view_food_log(food_log)
        elif choice == 3:
            print("Exiting the Calorie Tracker. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

calorie_tracker()


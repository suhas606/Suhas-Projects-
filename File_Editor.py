def user_input():
    print("welcome to the file editor")
    print("1. Create File")
    print("2. Read File")   
    print("3. Write to File")
    print("4. Exit")
    return int(input("Enter your choice (1/2/3/4): "))

def create_file():
    file_name = input("Enter the name of the file to create: ")
    with open(file_name, 'w') as file:
        print(f"File '{file_name}' created successfully.")

def read_file():
    file_name = input("Enter the name of the file to read: ")
    try:
        with open(file_name, 'r') as file:
            content = file.read()
            print(f"Content of '{file_name}':\n{content}")
    except FileNotFoundError:
        print(f"File '{file_name}' not found.")

def write_to_file():
    file_name = input("Enter the name of the file to write to: ")
    content = input("Enter the content to write to the file: ")
    with open(file_name, 'a') as file:
        file.write(content )
        print(f"Content written to '{file_name}' successfully.")
    
def file_editor():
    while True:
        choice = user_input()
        if choice == 1:
            create_file()
        elif choice == 2:
            read_file()
        elif choice == 3:
            write_to_file()
        elif choice == 4:
            print("Exiting the File Editor. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
    
file_editor()

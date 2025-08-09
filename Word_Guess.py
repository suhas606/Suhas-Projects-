import random

def get_random_word():
    words = ["python", "java", "kotlin", "javascript"]
    return random.choice(words)

def word_status(word, guessed_letters):
    display = ""
    for letter in word:
        if letter in guessed_letters:
            display += letter 
        else:
            display += "_"
    return display

def play_game():
    secret_word = get_random_word()
    guessed_letters = []
    attempts = 8
    print("Welcome to the Word Guessing Game!")
    print("Try to guess the word. You have 8 attempts.")
    print("secret_word:", word_status(secret_word, guessed_letters)) 
    while attempts > 0:
        guess = input("Enter a letter : ").lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single alphabetic character.")
            continue
        if guess in guessed_letters:
            print("You have already guessed that letter.")
            continue
        guessed_letters.append(guess)
        if guess in secret_word:
            print("Good guess!")
        else:
            attempts -= 1
            print("Wrong guess. Attempts left:", attempts)
        current_status = word_status(secret_word, guessed_letters)
        print("Current word status:", current_status)
        if "_" not in current_status:
            print("Congratulations! You've guessed the word:", secret_word)
            break
        if "_" in current_status and attempts == 0:
            print("Sorry, you've run out of attempts. The word was:", secret_word)
            break

play_game()
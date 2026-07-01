import random


# Predefined words list
words = [
    "python",
    "computer",
    "program",
    "keyboard",
    "developer"
]


# Select random word
secret_word = random.choice(words)

guessed_letters = []

wrong_guesses = 0
max_wrong_guesses = 6


print("===== HANGMAN GAME =====")
print("Guess the word one letter at a time!")
print("You have 6 wrong guesses allowed.\n")


while wrong_guesses < max_wrong_guesses:

    # Display current word status
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "


    print("\nWord:", display_word)


    # Check win condition
    if all(letter in guessed_letters for letter in secret_word):
        print("\n🎉 Congratulations! You guessed the word:")
        print(secret_word)
        break


    guess = input("\nEnter a letter: ").lower()


    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue


    if guess in guessed_letters:
        print("You already guessed this letter.")
        continue


    guessed_letters.append(guess)


    # Check guess
    if guess in secret_word:
        print("Correct guess!")
    else:
        wrong_guesses += 1
        print("Wrong guess!")
        print("Remaining chances:", max_wrong_guesses - wrong_guesses)



else:
    print("\n😢 Game Over!")
    print("The correct word was:", secret_word)


print("\nThank you for playing Hangman!")
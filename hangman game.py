import random

# List of predefined words
words = ["python", "computer", "program", "developer", "database"]

# Select a random word
word = random.choice(words)

# Store guessed letters
guessed_letters = []
# Number of incorrect guesses allowed
incorrect_guesses = 6

# Display the word with underscores
display_word = ["_"] * len(word)

print("        HANGMAN GAME")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses.")
print()

while incorrect_guesses > 0 and "_" in display_word:

    print("Word:", " ".join(display_word))
    print("Guessed letters:", " ".join(guessed_letters))
    print("Incorrect guesses left:", incorrect_guesses)

    guess = input("Enter a letter: ").lower()

    # Check whether input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        print()
        continue

    # Check if letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        print()
        continue

    guessed_letters.append(guess)

    # Check if guessed letter is in the word
    if guess in word:
        print("Correct guess!")

        for i in range(len(word)):
            if word[i] == guess:
                display_word[i] = guess
    else:
        incorrect_guesses -= 1
        print("Wrong guess!")

    print()

# Game result
if "_" not in display_word:
    print("Congratulations! You won!")
    print("The word was:", word)

else:
    print("Game Over!")
    print("The word was:", word)

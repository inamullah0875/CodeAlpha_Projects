import random

# List of 5 predefined words
words = ["python", "computer", "developer", "programming", "keyboard"]

# Select a random word
secret_word = random.choice(words)

# Create blanks for the hidden word
display_word = ["_"] * len(secret_word)

# Store guessed letters
guessed_letters = []

# Maximum incorrect guesses
max_attempts = 6
wrong_guesses = 0

print("=" * 40)
print("        WELCOME TO HANGMAN GAME")
print("=" * 40)

# Main game loop
while wrong_guesses < max_attempts and "_" in display_word:

    print("\nWord:", " ".join(display_word))
    print("Guessed letters:", ", ".join(guessed_letters))
    print("Remaining attempts:", max_attempts - wrong_guesses)

    # Ask the player for a letter
    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one letter.")
        continue

    # Check if the letter was already guessed
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # Add the letter to guessed letters
    guessed_letters.append(guess)

    # Check if the letter is in the secret word
    if guess in secret_word:
        print("Correct guess! ✅")

        # Reveal the correct letter
        for index in range(len(secret_word)):
            if secret_word[index] == guess:
                display_word[index] = guess

    else:
        wrong_guesses += 1
        print("Wrong guess! ❌")


# Display the final result
print("\n" + "=" * 40)

if "_" not in display_word:
    print("Congratulations! You won! 🎉")
    print("The word was:", secret_word)
else:
    print("Game Over! 😔")
    print("The word was:", secret_word)

print("=" * 40)
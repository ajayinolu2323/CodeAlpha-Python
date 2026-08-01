import random

# List of predefined words
words = ["python", "computer", "camera", "school", "apple"]

# Randomly choose a word
secret_word = random.choice(words)

# Store guessed letters
guessed_letters = []

# Maximum wrong guesses
max_wrong_guesses = 6
wrong_guesses = 0

print("=" * 40)
print("      WELCOME TO HANGMAN GAME")
print("=" * 40)

while wrong_guesses < max_wrong_guesses:

    # Display current progress
    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)

    # Check if player has guessed the word
    if "_" not in display_word:
        print("\n🎉 Congratulations! You Won!")
        print("The word was:", secret_word)
        break

    # Get user input
    guess = input("Enter a letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet.")
        continue

    # Check repeated guess
    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check correct or wrong
    if guess in secret_word:
        print("✅ Correct Guess!")
    else:
        wrong_guesses += 1
        print("❌ Wrong Guess!")
        print("Remaining Chances:", max_wrong_guesses - wrong_guesses)

# If player loses
if wrong_guesses == max_wrong_guesses:
    print("\n💀 Game Over!")
    print("The correct word was:", secret_word)

print("\nThank you for playing Hangman!")
input("\nPress Enter to exit...")
play_again = input("Do you want to play again? (y/n): ").lower()

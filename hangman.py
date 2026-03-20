import random

# Predefined list of 5 words
word_list = ["apple", "tiger", "chair", "robot", "plant"]

# Randomly choose a word
chosen_word = random.choice(word_list)

# Create a list of underscores for hidden word
display = ["_"] * len(chosen_word)

# Track guessed letters
guessed_letters = []

# Incorrect guess counter
incorrect_guesses = 0
max_incorrect = 6

print("🎮 Welcome to Hangman!")
print("Guess the word, one letter at a time.")
print("You have 6 incorrect guesses allowed.\n")

# Game loop
while incorrect_guesses < max_incorrect and "_" in display:
    print("Word:", " ".join(display))
    guess = input("Enter a letter: ").lower()

    # Check if input is valid
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter a single valid letter.\n")
        continue

    if guess in guessed_letters:
        print("⚠️ You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    # Check if guess is correct
    if guess in chosen_word:
        print("✅ Correct guess!\n")
        for i in range(len(chosen_word)):
            if chosen_word[i] == guess:
                display[i] = guess
    else:
        incorrect_guesses += 1
        print(f"❌ Wrong guess! Attempts left: {max_incorrect - incorrect_guesses}\n")

# Game result
if "_" not in display:
    print("🎉 Congratulations! You guessed the word:", chosen_word)
else:
    print("💀 Game Over! The word was:", chosen_word)
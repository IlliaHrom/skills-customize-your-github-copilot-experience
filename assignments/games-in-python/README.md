
# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build a complete Hangman word-guessing game using Python strings, loops, conditionals, random selection, and user input.

## 📝 Tasks

### 🛠️ Set Up the Hidden Word

#### Description
Create a Python program that selects a word and prepares it for the player to guess.

#### Requirements
Completed program should:

- Store at least five words in a predefined list.
- Randomly select one word for the player to guess.
- Display the hidden word with underscores for each unguessed letter.
- Start the game with a defined number of incorrect attempts remaining.

### 🛠️ Process Player Guesses

#### Description
Allow the player to guess letters and update the game state after each guess.

#### Requirements
Completed program should:

- Prompt the user to enter one letter per turn.
- Reveal every matching letter in the hidden word.
- Show the current progress in `_ _ _` format.
- Decrease the attempts remaining only for incorrect guesses.
- Prevent already guessed letters from reducing the attempts remaining.

### 🛠️ Complete the Game

#### Description
Continue the game until the player has guessed the word or used all incorrect attempts.

#### Requirements
Completed program should:

- End with a win message when every letter is revealed.
- End with a loss message when no attempts remain.
- Reveal the hidden word in the final game message.

from wonderwords import RandomWord

MAX_WRONG = 6


def get_word(generator):
    """Return a random noun of 4 to 8 letters."""
    while True:
        word = generator.word(include_parts_of_speech=["nouns"],
                              word_min_length=4, word_max_length=8).lower()
        if word.isalpha():
            return word


def play_round(word):
    """Play one round. Return True if the player wins."""
    guessed = []      
    wrong = 0         

    print("\nNew round!")
    print(f"The word has {len(word)} letters.")
    print(f"Guess the word. You can make {MAX_WRONG} wrong guesses.")

    while wrong < MAX_WRONG:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter + " "
            else:
                display += "_ "

        print("\nWord:", display)
        print("Guessed letters:", ", ".join(guessed) if guessed else "none")
        print("Wrong guesses left:", MAX_WRONG - wrong)

        if "_" not in display:
            print(f"\nYou win! The word was '{word}'.")
            return True

        guess = input("Guess a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that letter.")
        else:
            guessed.append(guess)
            if guess in word:
                print("Correct!")
            else:
                wrong += 1
                print("Wrong!")

    print(f"\nGame over! The word was '{word}'.")
    return False


def play_hangman():
    print("Welcome to Hangman!")
    wins = 0
    losses = 0
    generator = RandomWord()

    while True:
        word = get_word(generator)

        if play_round(word):
            wins += 1
        else:
            losses += 1
        print(f"Score: {wins} won, {losses} lost")

        again = input("Play again? (y/n): ").strip().lower()
        while again not in ["y", "n"]:
            again = input("Please type y or n: ").strip().lower()
        if again == "n":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    play_hangman()

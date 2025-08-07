import random

words = ["python", "machine", "learning", "programming", "hangman"]

def hangman():
    word = random.choice(words)
    guessed = []
    tries = 6

    print("Welcome to Hangman!")

    while tries > 0:
        display = ""
        for letter in word:
            if letter in guessed:
                display += letter
            else:
                display += "_"
        print("Word:", display)

        if display == word:
            print("You win! The word was:", word)
            break

        guess = input("Guess a letter: ").lower()

        if guess in guessed:
            print("You already guessed that letter.")
            continue

        if guess in word:
            print("Good guess!")
            guessed.append(guess)
        else:
            print("Wrong guess!")
            guessed.append(guess)
            tries -= 1
            print("Tries left:", tries)

    if tries == 0:
        print("You lose! The word was:", word)

if __name__ == "__main__":
    hangman()
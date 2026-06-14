import random
import string

WORDS = {
    "KITE", "SUMMER", "CLASSMATE", "EVE", "CLASSES",
    "INSTITUTE", "SNAP", "SCOTCH", "POPPINS", "KIND",
    "SOUND", "HOSPITAL", "JUGGLER", "ZEBRA", "NUGGETS",
    "WATERMELON", "FEVER", "NATURE", "BEANS", "KIDNEY",
    "BUTTERSCOTCH", "HEART", "ATEMPT", "EXCEPTION", "ICEBERG"
}


ALPHABETS = set(string.ascii_uppercase)
LIFELINES = 3


word = random.choice(list(WORDS))
lifelines = LIFELINES

# -----------------------------------
# CREATE DISPLAY WORD (HALF BLANKS)
# -----------------------------------
length = len(word)

blank_count = length // 2
blank_count = max(1, blank_count)   # safety

# random blank positions
blank_positions = set(random.sample(range(length), blank_count))
print("--++",blank_positions)

display_word = []
for i in range(length):
    if i in blank_positions:
        display_word.append("_")
    else:
        display_word.append(word[i])

guessed_letters = set()

print("\n🎮 LETTER GUESSING GAME STARTED 🎮")



while lifelines > 0 and "_" in display_word:

    print("\nWord :", " ".join(display_word))
    print("Lifelines :", lifelines)

    guess = input("Guess a letter (A-Z): ").upper()

    if len(guess) != 1 or guess not in ALPHABETS:
        print("❌ Please enter a valid single alphabet.")
        continue

    if guess in guessed_letters:
        print("⚠ You already guessed this letter.")
        continue

    guessed_letters.add(guess)

    # CHECK GUESS
    if guess in word:
        print("✅ Correct guess!")

        for i in range(length):
            if word[i] == guess:
                display_word[i] = guess
    else:
        lifelines -= 1
        print("❌ Wrong guess!")

# RESULT
if "_" not in display_word:
    print("\n🎉 CONGRATULATIONS! YOU WON 🎉")
    print("Word was:", word)
else:
    print("\n💀 GAME OVER!")
    print("Correct word was:", word)

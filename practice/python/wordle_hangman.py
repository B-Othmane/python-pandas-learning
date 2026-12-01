import random

words = [
    "apple", "about", "above", "actor", "acute", "admit", "adopt", "adult",
    "after", "again", "agent", "agree", "ahead", "alarm", "album", "alert",
    "alien", "alive", "allow", "alone", "along", "alter", "among", "anger",
    "angle", "angry", "animal", "ankle", "answer", "apart", "apple", "apply",
    "arena", "argue", "arise", "array", "arrow", "aside", "asset", "audio",
    "avoid", "awake", "award", "aware", "awful", "badge", "basic", "basis",
    "beach", "beard", "beast", "begin", "being", "below", "bench", "berry",
    "birth", "black", "blame", "blank", "blast", "blind", "block", "blood",
    "board", "brain", "brand", "brave", "bread", "break", "brick", "brief",
    "bring", "broad", "brown", "build", "built", "burst", "cabin", "cable",
    "camel", "candy", "carry", "catch", "cause", "chain", "chair", "charm",
    "cheap", "check", "chest", "chief", "child", "china", "choose", "chord",
    "claim", "class", "clean", "clear", "climb", "clock", "close", "cloud",
    "coach", "coast", "color", "comic", "common", "count", "court", "cover",
    "craft", "crane", "crazy", "cream", "crime", "cross", "crowd", "crown",
    "crush", "daily", "dance", "death", "delay", "depth", "devil", "diary",
    "dirty", "doubt", "dozen", "draft", "drama", "dream", "dress", "drink",
    "drive", "earth", "eight", "elite", "empty", "enemy", "enjoy", "enter",
    "equal", "error", "event", "every", "exact", "exist", "extra", "faith",
    "false", "fault", "favor", "feast", "field", "fifth", "fight", "final",
    "first", "flame", "flash", "fleet", "floor", "flour", "focus", "force",
    "forest", "forth", "found", "frame", "frank", "fresh", "front", "fruit",
    "giant", "given", "glass", "globe", "glory", "grace", "grade", "grain",
    "grand", "grant", "grass", "grave", "great", "green", "group", "guard",
    "guess", "guest", "guide", "happy", "heart", "heavy", "hello", "horse",
    "hotel", "house", "human", "ideal", "image", "imply", "index", "inner",
    "input", "issue", "ivory", "jelly", "jewel", "joint", "judge", "juice",
    "knife", "knock", "known", "label", "large", "laser", "later", "laugh",
    "layer", "learn", "least", "leave", "legal", "lemon", "level", "light",
    "limit", "local", "logic", "lucky", "lunch", "magic", "major", "maker",
    "maple", "march", "match", "maybe", "mayor", "media", "mercy", "metal",
    "might", "minor", "model", "money", "month", "moral", "motor", "mount",
    "mouse", "movie", "music", "naive", "nerve", "never", "night", "noise",
    "north", "novel", "nurse", "ocean", "offer", "often", "olive", "order",
    "other", "outer", "owner", "paint", "panel", "paper", "party", "peace",
    "pearl", "phase", "phone", "photo", "piano", "piece", "pilot", "place",
    "plain", "plane", "plant", "plate", "point", "power", "press", "price",
    "pride", "prime", "print", "prize", "proof", "proud", "queen", "quick",
    "quiet", "radio", "raise", "range", "rapid", "ratio", "reach", "react",
    "ready", "realm", "rebel", "refer", "relax", "reply", "right", "river",
    "robot", "rough", "round", "royal", "rural", "scale", "scene", "scope",
    "score", "sense", "serve", "seven", "shade", "shake", "shape", "share",
    "sharp", "sheep", "shift", "shirt", "shock", "shoot", "short", "sight",
    "silly", "since", "skill", "sleep", "small", "smart", "smile", "smoke",
    "snake", "solar", "solid", "solve", "sound", "south", "space", "spare",
    "speak", "speed", "spell", "spend", "spice", "spirit", "split", "sport",
    "staff", "stage", "stand", "start", "state", "steam", "steel", "stick",
    "still", "stock", "stone", "storm", "story", "strip", "study", "style",
    "sugar", "super", "table", "taste", "teach", "thank", "their", "theme",
    "there", "thick", "thing", "think", "third", "those", "three", "throw",
    "tiger", "tight", "title", "today", "token", "total", "touch", "tower",
    "track", "trade", "train", "treat", "trend", "trial", "tribe", "trick",
    "truck", "trust", "truth", "uncle", "under", "union", "unique", "until",
    "upper", "upset", "urban", "usual", "value", "video", "visit", "voice",
    "waste", "watch", "water", "wheel", "where", "which", "while", "white",
    "whole", "woman", "world", "worry", "worth", "would", "write", "wrong",
    "young", "youth", "zebra"
]

game = int(input("1 for hangman, 2 for wordle: "))

if game == 1:
    # Hangman
    print("Let's play Hngman!")
    word = random.choice(words)

    score = 0
    guess = ""
    result = ["-", "-", "-", "-", "-"]

    print(word)
    while True:
        guess = input("Enter your letter: ").lower()

        if guess.isalpha() == False:
                print(f"Not Valid: ")

        else:
            for letter in range(len(word)):
                 if guess in word:
                    if guess == word[letter]:
                        result[letter] = guess

        print(" ".join(result))
        score += 1

        if "-" not in result:
            break

    print(f"Congrats! You guessed the word {word} in {score} attempts!")

else:
    # Worlde
    print("Let's play Wordle!")

    #🟩 Green
    #🟨 Yellow
    #⬛ Gray

    for_wordle = [word for word in words if len(word) == 5]
    word = random.choice(for_wordle)

    score = 0
    guess = ""


    #print(word)
    while score < 5:
        emoji = ["⬛", "⬛", "⬛", "⬛", "⬛"]
        guess = input("Enter your guess: ").lower()

        if guess.isalpha() == False:
                print(f"Not Valid: ")

        elif len(guess) != len(word):
            print(f"The word is 5 letters long.")


        else:
            remaining = list(word)

            for letter in range(5):
                if guess[letter] == word[letter]:
                    emoji[letter] = "🟩"
                    remaining.remove(guess[letter])

            for letter in range(5):
                if emoji[letter] == "🟩":
                    continue

                if guess[letter] in remaining:
                    emoji[letter] = "🟨"
                    remaining.remove(guess[letter])

            score += 1

            print("".join(emoji))
            print(" ".join(guess))

print(f"The word was {word}.")

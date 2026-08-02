import random
low_attempt_messages = [
    "The clock is ticking...",
    "The number is getting smug.",
    "Pressure makes diamonds. Or bugs.",
    "Your chances are disappearing faster than free Wi-Fi.",
    "The number is starting to think it's unbeatable.",
    "This is becoming a very expensive guessing hobby.",
    "Even the number is getting nervous now.",
     "Tick... Tock... The random generator waits.",
    "The odds aren't terrible... yet.",
     "Every wrong guess makes the number grin wider.",
    "This is where legends are made. Or embarrassing losses.",
    "Hope is still alive. Slightly out of breath, but alive."
]

win_messages = [
    "Nice! You got it.",
    "Even the random number generator looked surprised.",
    "Victory tastes better than debugging.",
    "Congratulations! The number finally surrendered.",
    "You beat pure randomness. Impressive.",
    "Mission accomplished. The number never stood a chance.",
    "That's one lucky guess... or excellent deduction.",
    "You cracked the code!",
    "The secret number has accepted defeat.",
    "Your keyboard may now rest."
]

lose_messages = [
    "The secret number escapes another day.",
     "Better luck next round.",
    "The number wins this battle.",
    "Randomness remains undefeated today.",
    "The secret number is taking a victory lap.",
    "So close... assuming close means somewhere between 1 and 100.",
    "The number thanks you for the entertainment.",
    "Defeat builds character. Allegedly.",
    "The random generator celebrates another victory.",
    "You fought bravely. The number disagrees."
]

invalid_input = [
    "Numbers only. The keyboard contains letters, but they aren't invited.",
    "That's creative. Unfortunately, Python disagrees.",
    "I'm looking for a number, not modern art.",
    "Nice try. Digits only.",
    "The rules are simple. The keyboard is making them look complicated.",
    "That isn't a valid number. Reality has standards.",
    "Even the computer is confused by that input.",
    "Please enter something the calculator would recognize.",
    "The secret number refuses to compete against that input.",
    "Let's stick to numbers before the universe gets any stranger."
]

first_try_messages = [
    "First try?! Either you're psychic or unbelievably lucky.",
    "One guess. One victory. Show-off.",
    "The random generator would like a rematch.",
    "That was suspiciously good.",
    "Well... that game ended quickly."
]
while True:
    guess_number = random.randint(1,100)

    count = 0
    print("Choose Difficulty Level")
    print("Easy")
    print("Medium")
    print("Hard")
    modes = ("easy","medium","hard")
    while True:
        choice = input("Enter Your Choice: ").lower()
        if choice in modes:
            break
        else:
            print(random.choice(invalid_input))
    print(f"You choose {choice} mode")
    if choice == "easy":
        attempts = 10
    elif choice == "medium":
        attempts = 7
    elif choice == "hard":
        attempts = 5
    print(f"You have only {attempts} attempts")
    while True:
        if attempts <= 4:
            print(random.choice(low_attempt_messages))
        while True:
            number = input("Enter number: ")
            if number.isdigit():
                number = int(number)
                if number < 1 or number > 100:
                    print(random.choice(invalid_input))
                else:
                    break
            else:
                print(random.choice(invalid_input))
        attempts -= 1
        count += 1

        if number == guess_number and count == 1:
            print(random.choice(first_try_messages))
            break
        if number == guess_number:
            print(random.choice(win_messages))
            break
        print(f"Attempts left {attempts}")
        if attempts == 0:
            print(random.choice(lose_messages))
            print(f"Hard luck secret number is {guess_number}")
            break
        elif number > guess_number:
            print("Too high")
        elif number < guess_number:
            print("Too low")
    print(f"Number of attempts taken {count}")
    print("Play again? (y/n)")
    selection = ["1","2"]
    
    while True:
        play_again = input("Enter 1 for Yes and 2 for No: ")
        if play_again in selection:
            break
        else:
            print("Invalid Input")
    if play_again == "1":
        continue
    if play_again == "2":
        break

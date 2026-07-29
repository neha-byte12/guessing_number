import random

guess_number = random.randint(1,100)
count = 0
print("Choose Difficulty Level")
print("Easy")
print("Medium Pres")
print("Hard")
modes = ("easy","medium","hard")
while True:
    choice = input("Enter Your Choice: ").lower()
    if choice in modes:
        break
    else:
        print("Please choose correct option")
print(f"You choose {choice} mode")
if choice == "easy":
    attempts = 10
elif choice == "medium":
    attempts = 7
elif choice == "hard":
    attempts = 5
print(f"You have only {attempts} attempts")
while True:
    
    while True:
        number = input("Enter number: ")
        if number.isdigit():
            number = int(number)
            if number < 1 or number > 100:
                print("Please enter number in range 1 to 100")
            else:
                break
        else:
            print("Please enter numbers only")
    attempts -= 1
    count += 1
    
    if number == guess_number:
        print("Congratulation you won")
        break
    print(f"Attempts left {attempts}")
    if attempts == 0:
        print(f"Hard luck secerate number is {guess_number}")
        break
    elif number > guess_number:
        print("Too high")
    elif number < guess_number:
        print("Too low")
print(f"Number of attempts taken {count}")
        
import random 
while True:
    print("Welcome to the number guessing game!")

    while True:
        guessing_range = int(input("Enter your guessing range: "))

        if guessing_range > 0:
            break
        else:
            print("Invalid range! Please enter a number greater than 0.")
    number = random.randint(1,guessing_range)

    attempts = int(input("Enter your number of attempts: "))
    print(f"Guess a number between 1 and {guessing_range}.")

    for i in range(attempts):
        guess = int(input(f"Attempt {i+1}: "))

        if guess == number:
            print("Congratulations, you guessed the correct number!")
            if i+1 == 1:
                print(f"You won in {i+1} attempt!")
            else:
                print(f"You won in {i+1} attempts")
            break

        elif guess > number:
            print("Too high!")
        
        elif guess < number:
            print("Too low!")

    else:
        print("Attempts have finished!")

    again = input("Do you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thank you for playing!")
        break
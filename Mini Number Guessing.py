import random
print("********Welcome To The Game********")
print("\nRules: Enter only numbers no characters are allowed !\n")
print("---Let's Start the Game ---")
# <---------- The Main Game ---------->
secret_number=random.randint(1,100)
attempts = 0
while True:
    guess=int(input("\nGuess the number between (1-100): "))
    attempts+=1
    if guess == secret_number:
        if attempts==1:
            print("Congratulations, You Guessed the number in a single attempt !")
        else:
            print(f"Congratulations, You guessed the number right in {attempts} attempts !")
            print("Thank You !")
            break
    elif guess < secret_number:
        print("TOO LOW, TRY AGAIN")
    elif guess > 100:
        print("Enter The Number Between (1-100) Only ")
    else:
        print("TOO HIGH, TRY AGAIN")
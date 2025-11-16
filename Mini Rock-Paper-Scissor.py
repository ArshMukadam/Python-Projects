print("********WELCOME TO THE GAME********")
print("\nRules: Enter only numbers no characters are allowed\n")
print("Let's Start the Game\n")
print("Select the option from (1-4) only - \n")
import random
items={1:"Rock", 2:"Paper", 3:"Scissor"}
while True:
    user_input=int(input("1.Rock 2.Paper 3.Scissor 4.Quit : "))
    if user_input== 4 :
        break
    if user_input not in items:
        print("Invalid Move , Try again")
        continue
    user_choice=items[user_input]
    computer_choice=random.randint(1,3)
    computer_choice = random.choice(items)
    print(f"\nYou chose : {user_choice}")
    print(f"Computer chose : {computer_choice}")
    if user_choice==computer_choice:
        print("\nIts a tie!")
        break
    elif(user_choice == 1 and computer_choice== 3) or (user_choice == 2 and computer_choice== 1) or (user_choice == 3 and computer_choice== 2):
        print("\nYou Won!")
        break
    else:
        print("\nComputer Won")
        break
print("Thank you for playing")

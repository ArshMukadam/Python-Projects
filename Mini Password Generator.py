import random
import string
print("*******Welcome To Password Generator********")
print("\nSelect the mode: ")
a=int(input("\n1.Character Password or 2.Number Password : "))
if a >=3 :
    print("\nInvalid Number,Select option 1. or 2. Only")
elif a ==1:
    letters=string.ascii_letters
    characters=random.choices(letters,k=6)
    random_string="".join(characters)
    print("Your Generated Password is : ",random_string,"\n")
else:
    secret_number=random.randint(100000,999999)
    print("Your Generated Password is : ",secret_number,"\n")

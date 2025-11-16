import sys
print("*******Welcome to Kaun Banega Crorepati*******")
print("\n Let's Start the Game !")
print("\n Rules:\nSelect the correct options by entering their respective numbers !!!\n")
list=["Who Created Python ?","In Which year Python was Created ?","Which Symbol is used in Python to Comment out a specific line ?","Which is the mutable data type in Python ?"]
print(list[0])
Options=["1.Arsh Mukadam 2.Guido Van Rossum 3.Bredan Eich 4.Graydon Hoare","1.1988 2.1978 3.1989 4.1979","1.# 2.// 3./**/ 4.<!-- -->","1.tuple 2.string 3.int 4.list"]
print(Options[0])
ans=int(input("\nSelect the option: "))
if ans == 2:
    print("\nCongratulations,You won Rs.1 Crore !")
    print("\nLet's move to the next question ---> \n")
else:
    print("\nSorry,The Correct answer is 2.Guido Van Rossum")
    print("\nBetter Luck Next Time,Thank You !")
    sys.exit()
print(list[1])
print(Options[1])
ans=int(input("Select the option: "))
if ans == 3:
    print("\nCongratulations,You won Rs.2 Crores !")
    print("\nLet's move to the next question ---> \n")
else:
    print("\nSorry,The Correct answer is 3.1989")
    print("\nBetter Luck Next Time,Thank You !")
    print("You Won Total: Rs.1 Crore !!!")
    sys.exit()
print(list[2])
print(Options[2])
ans=int(input("Select the option: "))
if ans == 1:
    print("\nCongratulations,You won Rs.4 Crores !")
    print("\nLet's move to the next question ---> \n")
else:
    print("\nSorry,The Correct answer is 1.#")
    print("\nBetter Luck Next Time,Thank You !")
    print("You Won Total: Rs.3 Crores !!!")
    sys.exit()
print(list[3])
print(Options[3])
ans=int(input("Select the option: "))
if ans == 4:
    print("\nCongratulations,You won Rs.8 Crores !")
    print("You performed well and answered all questions right !!!\n")
else:
    print("\nSorry,The Correct answer is 4.list")
    print("\nBetter Luck Next Time,Thank You !")
    print("You Won Total: Rs.7 Crores !!!")
    sys.exit()
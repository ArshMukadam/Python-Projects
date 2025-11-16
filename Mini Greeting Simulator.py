print("*******WELCOME*******\n")
time=int(input("Enter the time in (0-23) format: "))
if time < 12:
    print("\nGood Morning")
elif time < 18:
    print("\nGood Afternoon")
elif time < 21:
    print("\nGood Evening")
else:
    print("\nGood Night")
print("\n*******Thank you*******")
print("*******CALCULATOR*******")
num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
print("Select the operator: +  -  *  /  ")
operator=input("Enter operator: ")
if operator =="+":
    result= num1+num2
elif operator =="-":
    result= num1-num2
elif operator =="*":
    result= num1*num2
elif operator =="/":
    if num2 !=0:
        result= num1/num2
    else:
        result="Error: Cannot Divide By Zero"
print("Result:",result)
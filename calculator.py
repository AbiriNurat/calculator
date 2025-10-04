num1 = int(input("insert number1 here: "))
num2 = int(input("insert number2 here: "))
operation = input("insert an operation here: ")
if operation == "+":
    print(num1+num2)
elif operation == "and":
    print(num1+num2)
elif operation == "-":
    print(num1-num2)
elif operation == "/":
    print(num1/num2)
elif operation == "*":
    print(num1*num2)
elif operation == "**":
    print(num1**num2) 
elif operation == "multiply":
    print(num1*num2)
elif operation == "divide":
    print(num1/num2)
else:
    print("error")
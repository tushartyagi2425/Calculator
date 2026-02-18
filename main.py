#calculator
print("--------Calculator Is Ready To Use--------")
a=int(input("Enter number one: "))
b=int(input("Enter number two: "))

operation = input("Input the operation to be performed: ")

oper=["+","-","*","/","%","//","**"]

while(operation not in oper):
    print("--PLEASE ENTER A VALID OPERATION--")
    operation = input("Input the operation to be performed: ")

if operation=="+":
    print(f"Sum of {a} and {b} is {a+b}")  
elif operation=="-":
    print(f"Difference of {a} and {b} is {a-b}")
elif operation=="*":
    print(f"Product of {a} and {b} is {a*b}")
elif operation=="/":
    print(f"Division of {a} and {b} is {a/b}")
elif operation=="%":
    print(f"Modulo of {a} and {b} is {a%b}")
elif operation=="**":
    print(f"Power of {a} and {b} is {a**b}")    
else:
    print(f"Floor Division of {a} and {b} is {a//b}")                
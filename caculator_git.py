#Simple Calculator in python

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b
    
def division(a, b):
    if b == 0:
        print("Please enter valid nummber!")
    return a / b

print("Select anyone of the following operations ---> ")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Division")

choice = input("Which operation would you like to perform? : ")

#Taking input
num1 = float(input("Enter first number"))
num2 = float(input("Enter second number"))

#Forming decsion control statements
if choice == '1':
    print("Outcome : ",add(num1, num2))
elif choice == '2': 
    print("Outcome : ",subtract(num1, num2))
elif choice == '3':
    print("Outcome : ",multiply(num1, num2))
elif choice == '4':
    print("Outcome : ",division(num1, num2))
else:
    print("Invalid input! Please enter as per instruction" )
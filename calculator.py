def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    if b==0:
        return "Error:Cannot divide by zero."
    return a/b

while True:
    print("\n__________SIMPLE CALCULATOR____________")
    print("1:To Add")
    print("2:To Subtract")
    print("3:To Multiply")
    print("4:To Divide")
    print("5:Exit")

    choice=int(input("Enter your choice(1-5):"))
     
    if choice==5:
        print("Thankyou for using the calculator!")
    if choice in [1,2,3,4]:
        a=float(input("Enter first number:"))
        b=float(input("Enter second number:"))
         
        if choice==1:
            print("Result:",add(a,b))
        elif choice==2:
            print("Result:",sub(a,b))
        elif choice==3:
            print("Result:",multiply(a,b))
        elif choice==4:
            print("Result:",divide(a,b))
    else:
        print("Invalid choice")

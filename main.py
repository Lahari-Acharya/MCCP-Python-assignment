import mymath
while True:
    print("\n________MY MATH MODULE_________")
    print("1:Find factorial")
    print("2:Check prime number")
    print("3:Reverse a number")
    print("4:Exit")

    choice=int(input("Enter your choice:"))

    if choice==1:
        num=int(input("Enter a number:"))
        ans=mymath.factorial(num)

        if ans is None:
            print("Factorial is not defined for negative number:")
        else:
            print("Factorial=",ans)

    elif choice==2:
        num=int(input("Enter a number:"))
        if mymath.is_prime(num):
            print(f'{num} is a prime number')
        else:
            print(f"{num} is not a prime number")

    elif choice==3:
        num=int(input("enter a number:"))
        print("Reversed number=",mymath.reverse_number(num))

    elif choice==4:
        print("Program ended")
        break

    else:
        print("Invalid choice.please try again")

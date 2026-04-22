# Simple Calculator

while True:
    a = int(input("enter a first number: "))
    b = int(input("enter a second number: "))
    print("\n1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    
    choice = int(input("choose the oparator(1-4): "))
    if choice == 1:
        print("Result =", a+b)
    elif choice == 2:
        print("Result =", a-b)
    elif choice == 3:
        print("Result =", a*b)
    elif choice == 4:
        if b !=0:
            print("Result =", a/b)
        else:
            print("Error: division by zero")
    else:
        print("invalid choice, try again")
        continue
    cont = input("Do you want to continue?(yes/no): ")
    if cont.lower() == "no":
        break



while 1:

    print(''' 
    Menu
    1.Addition
    2.Subtraction
    3.Muliplication
    4.Division
    5.Exit
    ''')


    choice=int(input("PLease Enter Your Choice:"))

    num1=int(input("Enter the First Number :"))
    num2=int(input("Enter the Second Number :"))

    match choice:
        case 1:
            print(f"Addition of {num1} and {num2} is {num1+num2}")
        case 2:
            if num1>num2:
                print(f"Subtraction of {num1} and {num2} is {num1-num2}")
            else:
                print(f"Subtraction of {num2} and {num1} is {num2-num1}")
        case 3:
            print(f"Multiplication of {num1} and {num2} is {num1*num2}")
        case 4:
            print(f"Division of {num1} and {num2} is {num1/num2}")
        case 5:
            break
        case _:
            print("Invalid Choice!")

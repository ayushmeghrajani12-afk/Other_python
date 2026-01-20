str1=""
Final_Amount=0
while True:
    print('''\n\n\n ------------------------------Menu------------------------------------------
                                1. Idli    price = 50rs/p
                                2. Burger  price = 100rs/p
                                3. Dosa    price = 120rs/p
                                4.Pizza    price=180rs/p
                                    ''')

    choice = int(input("Please Enter the Choice :"))


    match choice:
        case 1:
            print("You have selected Idli!!!")
            amount1=int(input("Enter the No of Pieces :"))
            print(f"The  Amount for the Desired Order : {amount1*50}Rs")
            Final_Amount = Final_Amount + amount1*50
            str2 = f"{amount1} Idli"
            str1=str1+str2
            str1=str1+"\n"
        case 2:
            print("You have selected Burger!!!")
            amount2=int(input("Enter the No of Pieces :"))
            print(f"The  Amount for the Desired Order : {amount2*100}Rs")
            Final_Amount = Final_Amount + amount2*100
            str2 = f"{amount2} Burger"
            str1=str1+str2
            str1=str1+"\n"

        case 3:
            print("You have selected Dosa!!!")
            amount3=int(input("Enter the No of Pieces :"))
            print(f"The  Amount for the Desired Order : {amount3*120}Rs")
            Final_Amount = Final_Amount + amount3*120
            str2 = f"{amount3} Dosa"
            str1=str1+str2
            str1=str1+"\n"

        case 4:
            print("You have selected Pizza!!!")
            amount4=int(input("Enter the No of Pieces :"))
            print(f"The  Amount for the Desired Order : {amount4*180}Rs")
            Final_Amount = Final_Amount + amount4*180
            str2 = f"{amount4} Pizza"
            str1=str1+str2
            str1=str1+"\n"

        case _:
            print("Invalid Choice!")

    choice2=input("Do you want to add More Itmes y or no?")
    if choice2=='y' or choice2=='Y':
        True
    elif choice2=='n' or choice2=='N':
        break
print("\n")
print(f'''Your Order :
{str1}
Your Total Bill {Final_Amount}Rs
''')
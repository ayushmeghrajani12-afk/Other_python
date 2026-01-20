day = int(input("Enter Number of the day according to the week calendar :"))
match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")
    case 6:
        print("Saturday")
    case 7:
        print("Sunday")
    case _:
        print("Please enter a Valid Day!")


print("Ending....")


# lab task : Enter month name from user and display days according 
# for example : July - 31
# using match case and in operator


# for lab tasks :
#     ask user about the start and end and increment value and print accordingly
#     start : 100
#     end : 500
#     increment : 5


# Lab task : all programs to be done with while loop and food menu - (Menu Driven program)
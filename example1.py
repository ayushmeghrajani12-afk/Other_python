# # print("Enter Two Numbers...")
# # num1=int(input("Please Enter the first Number :"))
# # num2=int(input("Please Enter the Second Number :"))
# # print(f"The difference of the Numbers would be {num1-num2}")


# # def sub(a, b) :32
# #     return a-b

# # var=sub(num1,num2)

# # print(f"Difference through function would be: {var}")

# # name="Ayush"
# # name = name[0:3]
# # print(f"Shortend name uing string spliter : {name}")

# number=int(input("Enter a Number :"))
# sum=0

# for i in range(number) :
#     sum=sum+i

# print(f"Sum upto n Numbers : {sum}")


# fruits = ["apple", "banana", "pineapple"]

# for i in fruits :
#     print(f"Fruit in the array : {i}")

# print("Entered fruits are subject to risk and ","This is to inform you that the subjext is neither tolrable and cant be tolrated!", sep="Jojo")
# print("Subject to Conditions and other terms")




def bank_account(balance, user_name, amount, pin) :  
    if amount<500 :
        print("Entered Amount is Invalid. Please Enter a Valid Amount")
    else:
        balance=+amount
        print(f"Total Balance of the Account : {balance}")
    
    if user_name=="Ayush" :
        print("User-Identified!")
    else:
        print("User-UnIdentified")
    
    if pin==2332:
        print("Entered Pin is Valid ")
    else:
        print("Entered Pin is Invalid")
    

bank_account(200,"Ayush",5000,2332)
number=int(input("Enter the Number:"))

if number%2==0:
    print("Number is Valid!")

    i=1
    while i<=10:
        print(f"{i}*{number} = {i*number}")
        i+=1

    # print("Using For Loop")

    # for i in range(1,11,1):
    #     print(f"{i}*{number} = {i*number}")

else:
    print("Number is Invalid!!")

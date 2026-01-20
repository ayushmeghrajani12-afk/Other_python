number=int(input("Enter a Number:"))
for i in range(number,0,-1):
    for j in range(i):
        print(i,end=" ")
    print()
number = int(input("Enter a Number :"))
flag=0

def sqrt(n):
    return n**(1/2)

x = int(sqrt(number))

for i in range(2,x,1):
    if number%i==0:
        print("Number is Not a Prime!")
        flag=1
        break

if flag==0:
    print("Number is Prime")
        

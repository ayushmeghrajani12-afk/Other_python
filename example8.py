def sqrt(n):
    return n**(1/2)

for i in range(2,101,1):
    x = int(sqrt(i))
    for j in range(2,x,1):
        if i%j==0:
            print(f"{i} is a composite Number!")
        else:
            print(f"{i} is a Prime Number!")


# lab task :
# Count Total Number of Prime Numbers and not a prime number in 1-100

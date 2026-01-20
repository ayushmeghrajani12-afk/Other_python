count=0
def sqrt(number):
    return number**(1/2)

for i in range(1,101):
    for j in range(2,i):
        if i%j==0:
            count=count+1
            continue

print(f"Number of Composite Number from 1-100 {count}")
print(f"Number of Prime Number from 1-100 {100-count}")

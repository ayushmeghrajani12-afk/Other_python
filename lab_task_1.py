start=int(input("Enter the Start Value :"))
end=int(input("Enter the End Value :"))
incr=int(input("Enter the Increment Value :"))

if start>end:
    start,end = end,start

for i in range(start,end+1,incr):
    print(i)

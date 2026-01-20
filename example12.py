str1 = "Ahmedabad"
str1 = str1.lower()
count=0
for i in str1:
    if i == 'a' or i=='e' or i=='i' or i=='o' or i=='u':
        count+=1
print(f"{count}")
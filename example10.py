# name=input("PLease Enter a Name :")
# for i in range(0,len(name)):
#     print(f"{name[i]} is at index {i}")

str1="Tops Tech"
# output should be chps Teto
str1_length = len(str1)
first_part = str1[0:2]
print(first_part)
last_part = str1[str1_length-2:]
print(last_part)
print(f"{str1.replace(last_part,first_part).replace(first_part,last_part)}")
# print(str1)

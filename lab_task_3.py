# lst = ['test1234','1234567890','9090909090','4567890','9876543211','45654','3445testwe']

# for number in lst:
#     if number.isdigit():
#         if len(number) == 10:
#             print(number)


# tuple_another = (23,11,45,951,75)
# tuple_another = [23,11,45,951,75]

# print(f"Sorted Tuple is : {sorted(tuple_another)}")
# tuple_another.sort()
# print("Sorted Tuple (Sort)",tuple_another)



# lst_numbers = [12,54,98]

# length = len(lst_numbers)

# for i in range(length-1,-1,-1):
#     print(lst_numbers[i])


# square of numbers and store in another list
# square_list=[]
# list_numbers = [1,2,3,4]
# square_list=[i*i for i in list_numbers if i%2==0]
# print(square_list)


# to convert list elements into uppercase


# list_mem = ['Ahmedabad','baroda']
# ans=[i.upper() for i in list_mem]
# print(ans)

dict2 = {"India" : "delhi", "France" : "paris", "Ireland" : "Dublin"}

print("Iterating keys only.....")
for i in dict2.keys():
    print(i)

print("Iterating Values......")
for i,j in dict2.items():
    print(i,j)

for i in dict2.keys():
    print(dict2[i])




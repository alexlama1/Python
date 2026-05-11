# bucket_list = [ "Sex", "Guitar", "Car", "Skydiving","Bike"]

# # print (bucket_list[0])
# # print (bucket_list[1])

# # bucket_list.append("Car")
# # bucket_list.insert(2,"Latina")
# # bucket_list.remove("Bike")
 
# del bucket_list[3]
# bucket_list.sort()
# bucket_list.reverse()

# print(bucket_list)

# # print(bucket_list[0])
# # print(bucket_list[1])
# # print(bucket_list[2])
# # print(bucket_list[3])
# # print(bucket_list[4])

# # for i in range(len(bucket_list)):
#    # print(bucket_list[i])

# # for b in bucket_list:
# #     print(b)

# i = 0
# while i <len(bucket_list):
#     print(bucket_list[i])
#     i+= 1

nested_list =[
    ["alex","aayush","arpan"],
    ["pratik","anish"],
    ["rahul","samna"],
]
for i in range(len(nested_list)):
    for j in range(len(nested_list[i])):
        print(nested_list[i][j])
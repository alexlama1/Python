# employee={
#     "name": "Ram",
#     "age" :20
# }

numbers= []

# for i in range(5):
#     num=int(input("enter the number:"))
#     numbers.append(num)
# total = sum(numbers)
# print("sum",total)

# def multiply(a,b):
#     return a*b

# for i in range(1,21):
#     if i % 2==0:
#         print(i)

# i=10
# while i >= 1:
#     print(i)
#     i -= 1

# students ={
#     "Aayush":100,
#     "Pratik":90,
#     "Alex":110,
# }

# for i in students.keys():
#     print(i)

# def check_odd_even(num):
#     if num % 2==0:
#         return "Even Ho"
#     else :
#         return "odd ho"
    
# def check_prime(num):
#     if num <=1:
#         return "Neither prime nor composite"
     
#     for i in range(2,num):
#         if num%i ==0:
#             return "composite"
#         return "Prime"
    
# numbers = int(input("Enter the number"))
# print("The number should be",check_odd_even(numbers))

# second_number= int(input("enter the second number"))
# print("The number is", check_prime(second_number))


import math
def check_odd_even(num):
    if num % 2==0:
        return "Even "
    else:
        return "Odd"
def check_prime_composite(num):
    if num <=1:
        return "not composite or not prime"
    for i in range(2,int(math.sqrt(num))):
        if num % i==0:
            return "Composite"
    
    return"Prime"

num = int(input("Enter thhe number:"))

print(f"{num} is {check_odd_even(num)} and {check_prime_composite(num)}")

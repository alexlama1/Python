def prime_number(num):
    if num < 2:
        return 0
    for i in range(2,num):
        if num % i == 0:
            return 0
    return 1
    
with open ("prime.txt","w") as file:
        for num in range(2,101):
            if prime_number(num)==1:
                print(num) 
                file.write(str(num)+"\n")
    
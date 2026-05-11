def sum (a,b):
    # execute sum
    return (a+b)

def diff (a,b):
    return (a-b)
    
def multiple (a,b):
    return (a*b)

def divide (a,b):
    if b==0:
        print("error")
    return (a/b)
# asking for input for a and b
num1=int(input("Enter your first num:"))
num2=int(input("Enter your second num:"))
# asking for action
action=int(input("Enter your action \n(1 for Add\n 2 for Sub \n 3 for Multiply \n 4 for divide):"))
# control statement to call function according to action
if(action ==1):
    print(sum(num1,num2))
elif(action==2):
    print(diff(num1,num2))
elif(action==3):
    print(multiple(num1,num2))
elif(action==4):
    print(divide(num1,num2))
else:
    print("Wrong operation ! Closing the program")
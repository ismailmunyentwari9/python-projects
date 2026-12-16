# def  addition(num1,num2):
#     # print("Addition of two numbers")
#     sum=num1+num2
#     if sum%2==0:
#         return True
#     else:
#         return False


# first_number=int(input("Enter first number:"))
# second_number=int(input("Enter second number:"))
# print(addition(first_number,second_number))


#.................GLOBAL VARIABLES...........
HeadPointer = 0

def ChangeHead():
    global HeadPointer
    HeadPointer = 5

ChangeHead()

print(HeadPointer)

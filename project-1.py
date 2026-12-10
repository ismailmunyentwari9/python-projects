num1=int(input("Enter the first Number:"))
num2=int(input("Enter the Second Number:"))
sum=num1+num2

print(sum)

if sum>=18:
    print("You're allowed to vote")
elif sum>10:
    print("About to be allowed to vote")
else:
    print("Not Allowed to vote")




print("Welcome to the Power Calculator!")
number=int(input("Enter the number: "))
power=int(input("Enter the power: "))
result=1
for i in range(power):
    result=result*number
print(number,"to the power of",power,"is",result)

A=int(input("Enter the first number:"))
B=int(input("Enter the second number:"))
print("1 is addition\n2 is subtraction\n3 is multiplication\n4 is division\n")
OPP=int(input("Enter the operation you want to perform:"))
if OPP==1:
    
    print("The sum of",A,"and",B,"is",A+B)
elif OPP==2:
    print("The difference of",A,"and",B,"is",A-B)
elif OPP==3:
    print("The product of",A,"and",B,"is",A*B)
elif OPP==4:
    if B==0:
        print("Error! cannot divide by zero.")
    else:
        print("The quotient of",A,"and",B,"is",A/B)
else:
    print("Invalid operation!")


n=int(input("Enter a number:"))
for i in range(1,11):
    print(n,"x",i,"=",n*i)
    
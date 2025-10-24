cbc = int(input("Enter a number : "))
abc = cbc
sum = 0
while abc>0:
    digit = abc%10 
    sum = sum + (digit**3)
    abc = abc//10
if sum == cbc:
    print("This is an armstrong number")
else :
    print("This is not an armstrong number")
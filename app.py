y = int(input("Enter a number or else : "))
if y == 0:
    y = int(input("Enter a number exept 0 : )"))
sum = 0
i = 1
while i <= y:
    sum = sum + i
    i = i + 1
print(sum)
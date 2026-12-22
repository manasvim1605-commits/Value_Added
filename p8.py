n=int(input("Enter a number: "))
ones = 0
temp = n

while temp > 0:
    ones += temp & 1
    temp >>= 1

print(ones)  

n=int(input("Enter a number: "))
pos=int(input("Enter position: "))
bit=int(input("Enter bit: "))

result = (n & ~(1 << pos))
print("Updated number:", result)
print(f"Binary: {result:b}")

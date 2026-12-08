def isPowerOfTwo(n):
        if(n & (n-1)==0):
            return True
        else:
            return False
print(isPowerOfTwo(2))

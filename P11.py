class Solution:
    def findComplement(self, num: int) -> int:
        result=0
        place=1
        while num >0:
            bit=num%2
            if bit ==0:
                result=result + (1*place)
            num=num//2
            place=place*2
        return result
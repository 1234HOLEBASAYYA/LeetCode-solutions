class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n<0:
            return False
        for i in range(0,20):
            if n==3**i:
                return True
        return False
        
        
        
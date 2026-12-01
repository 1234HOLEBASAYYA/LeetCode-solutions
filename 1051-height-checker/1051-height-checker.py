class Solution:
    def heightChecker(self, heights: list[int]) -> int:
        num=sorted(heights)
        count=0
        for i in range(len(num)):
            if num[i]!=heights[i]:
                count+=1
        return count
        
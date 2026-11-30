class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n=len(nums)
        list=[]
        nums=set(nums)
        for i in range(1,n+1):
            if i not in nums:
                list.append(i)
        return list

        
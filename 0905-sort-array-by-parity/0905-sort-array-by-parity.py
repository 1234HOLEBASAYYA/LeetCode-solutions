class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        e=0
        o=0
        while o<len(nums):
            if nums[o]%2==0:
                nums[o],nums[e]=nums[e],nums[o]
                e+=1
                o+=1
            else:
                o+=1
        return  nums


        
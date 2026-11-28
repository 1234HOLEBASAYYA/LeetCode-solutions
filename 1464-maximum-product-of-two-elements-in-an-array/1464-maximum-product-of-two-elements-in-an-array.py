class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        m=0
        s=0
        i=0
        for ch in range(len(nums)):
            if nums[ch]>m:
                s=m
                m=nums[ch]
                i=ch
            elif nums[ch]>s and ch!=i :
                s=nums[ch]
        #     if nums[ch]>m:
        #         m=nums[ch]
        #         i=ch
        # for ch in range(len(nums)):
        #     if nums[ch]>s and i!=ch:
        #         s=nums[ch]
        return (m-1)*(s-1)
        
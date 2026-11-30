class Solution:
    def findDuplicates(self, nums: list[int]) -> list[int]:
        list=[]
        mp={}
        for ch in nums:
            mp[ch]=mp.get(ch,0)+1
        for ch in mp:
            if mp[ch]==2:
                list.append(ch)
        return list

        
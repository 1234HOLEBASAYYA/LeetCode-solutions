class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        if k < 0:
            return 0

        if k == 0:
            return sum(nums.count(x) >= 2 for x in set(nums))

        count = 0
        nums = sorted(set(nums))

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[j] - nums[i] == k:
                    count += 1

        return count
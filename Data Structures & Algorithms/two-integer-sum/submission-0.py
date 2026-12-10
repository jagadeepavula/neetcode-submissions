class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i ,n in enumerate(nums):
            a = target - n
            if a in seen:
                return [seen[a],i]
            seen[n] = i
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}
        i = 0
        while i < len(nums):
            if nums[i] in seen:
                return True
            seen[nums[i]] = i
            i += 1
        return False
class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        seen = set(nums)

        for num in range(len(nums) + 1):
            if num not in seen:
                return num
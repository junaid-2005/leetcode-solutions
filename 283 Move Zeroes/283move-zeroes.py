class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        w = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[w], nums[i] = nums[i], nums[w]
                w +=1

        """
        Do not return anything, modify nums in-place instead.
        """
        
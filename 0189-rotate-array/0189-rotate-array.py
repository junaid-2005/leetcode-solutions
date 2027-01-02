class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        n = len(nums)
        k = k%n
        if k:
            nums[ : ] = nums[-k:] + nums[:-k]
         
        """
        Do not return anything, modify nums in-place instead.
        """
        
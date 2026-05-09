class Solution(object):
    def maxSubArray(self, nums):
        Sum_actual = nums[0]
        Sum_max = nums[0]

        for n in range(1, len(nums)):
            Sum_actual = max(nums[n],         
            Sum_actual+nums[n])
            Sum_max = max(Sum_max,Sum_actual)
        return Sum_max
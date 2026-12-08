class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = mini = maxi = nums[0]

        for i in range(1, len(nums)):
            temp = mini
            mini = min(nums[i], nums[i] * mini, nums[i] * maxi)
            maxi = max(nums[i], nums[i] * temp, nums[i] * maxi)
            res = max(res, maxi)
        
        return res


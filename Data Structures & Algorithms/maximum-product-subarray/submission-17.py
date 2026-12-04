class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        res = nums[0]
        mini = [0] * len(nums)
        maxi = [0] * len(nums)

        mini[0] = maxi[0] = nums[0]

        for i in range(1, len(nums)):
            if nums[i] == 0:
                mini[i] = maxi[i] = 0
            
            elif nums[i-1] == 0:
                mini[i] = maxi[i] = nums[i]

            else:
                mini[i] = min(nums[i] * mini[i-1], nums[i] * maxi[i-1], nums[i])
                maxi[i] = max(nums[i] * mini[i-1], nums[i] * maxi[i-1], nums[i])
            res = max(maxi[i], res)
        
        return res


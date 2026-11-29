class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        if len(nums) == 2:
            return max(nums[0], nums[1])
        
        def houseRobber(houses):
            a, b = houses[0], max(houses[0], houses[1])

            for i in range(2, len(houses)):
                a = max(b, a + houses[i])
                a, b = b, a
            
            return b

        return max(houseRobber(nums[:-1]), houseRobber(nums[1:]))
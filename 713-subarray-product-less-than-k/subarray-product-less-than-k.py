class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        n=len(nums)
        count=0
        prod=1
        left=0
        if k<=1:
            return 0
        for r in range(n):
            prod*=nums[r]
            while prod>=k:
                prod=prod//nums[left]
                left+=1
            count+=r-left+1
        return count
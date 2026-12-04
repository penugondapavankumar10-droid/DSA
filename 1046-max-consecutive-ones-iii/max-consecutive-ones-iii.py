class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n=len(nums)
        left=0
        zeros=0
        for i in range(n):
            if nums[i]==0:
                zeros+=1
            if zeros>k:
                if nums[left]==0:
                    zeros-=1
                left+=1
        return n-left
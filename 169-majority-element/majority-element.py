class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        n=len(nums)
        freq={}
        for i in nums:
            freq[i]=freq.get(i,0)+1
        res=float('-inf')
        for k,v in freq.items():
            if v>n//2 and k>res:
                res=k
        return res

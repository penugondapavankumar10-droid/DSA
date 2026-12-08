class Solution:
    def subarraysWithKDistinct(self, nums: list[int], k: int) -> int:
        n=len(nums)
        count=0
        left=0
        hm={}
        for r in range(n):
            hm[nums[r]]=hm.get(nums[r],0)+1
            while len(hm)>k:
                hm[nums[left]]-=1
                if hm[nums[left]]==0:
                    del hm[nums[left]]
                left+=1
            count+=r-left+1
        left=0
        hm={}
        for r in range(n):
            hm[nums[r]]=hm.get(nums[r],0)+1
            while len(hm)>k-1:
                hm[nums[left]]-=1
                if hm[nums[left]]==0:
                    del hm[nums[left]]
                left+=1
            count-=r-left+1
        return count
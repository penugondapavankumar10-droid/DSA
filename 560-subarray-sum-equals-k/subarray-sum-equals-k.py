class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n=len(nums)
        count=0
        prefixsum=0
        hm={0:1}
        for i in range(n):
            prefixsum+=nums[i]
            target=prefixsum-k
            if target in hm:
                count+=hm[target]
            hm[prefixsum]=hm.get(prefixsum,0)+1
        return count


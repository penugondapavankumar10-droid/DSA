class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        for i in arr:
            freq[i]=freq.get(i,0)+1
        count=0
        for i in freq:
            if freq[i]==1:
                count+=1
                if count==k:
                    return i
        return ""
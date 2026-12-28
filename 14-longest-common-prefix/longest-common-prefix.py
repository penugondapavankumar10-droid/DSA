class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs)==1:
            return strs[0]
        length=[]
        res=""
        for i in strs:
            length.append(len(i))
        mn=min(length)
        for i in range(mn):
            count=1
            for j in range(1,len(strs)):
                if strs[j][i]==strs[j-1][i]:
                    count+=1
                    if count==len(strs):
                        res+=strs[j][i]
                else:
                    return res
        return res
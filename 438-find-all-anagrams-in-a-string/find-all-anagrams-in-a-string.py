class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        res=[]
        if len(s)<len(p):
            return res
        mp={}
        for i in p:
            mp[i]=mp.get(i,0)+1
        left=0
        count=len(p)
        for right in range(len(s)):
            ch=s[right]
            val=mp.get(ch,0)
            if val>0:
                count-=1
            mp[ch]=val-1
            if right-left+1>len(p):
                leftchar=s[left]
                leftval=mp[leftchar]
                if leftval>=0:
                    count+=1
                mp[leftchar]=leftval+1
                left+=1
            if count==0:
                res.append(left)
        return res
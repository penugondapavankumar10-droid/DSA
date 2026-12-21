class Solution:
    def countSubstrings(self, s: str) -> int:
        count=0
        for i in range(len(s)):
            s2=""
            for j in range(i,len(s)):
                s2+=s[j]
                if s2==s2[::-1]:
                    count+=1
        return count
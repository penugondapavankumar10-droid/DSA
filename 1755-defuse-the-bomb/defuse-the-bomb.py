class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        n=len(code)
        ans=[]
        for i in range(n):
            if k>0:
                val=0
                for j in range(k):
                    ind=(i+j+1)%n
                    val+=code[ind]
                ans.append(val)
            elif k<0:
                val=0
                for j in range(abs(k)):
                    ind=(i+j+k)%n
                    val+=code[ind]
                ans.append(val)
            else:
                ans.append(0)
        return ans
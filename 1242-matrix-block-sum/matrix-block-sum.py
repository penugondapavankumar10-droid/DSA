class Solution:
    def matrixBlockSum(self, mat: list[list[int]], k: int) -> list[list[int]]:
        n=len(mat)
        m=len(mat[0])
        ans=[]
        for i in range(n):
            row=[0]*m
            ans.append(row)
        for i in range(n):
            for j in range(m):
                rl=i-k 
                cl=j-k
                if rl<0:
                    rl=0
                if cl<0:
                    cl=0
                rr=i+k+1
                cr=j+k+1
                if rr>n:
                    rr=n 
                if cr>m:
                    cr=m 
                s=0
                for a in range(rl,rr):
                    for l in range(cl,cr):
                        s+=mat[a][l]
                ans[i][j]=s
        return ans
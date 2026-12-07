class Solution:
    def totalFruit(self, fruits: list[int]) -> int:
        n=len(fruits)
        map={}
        left=0
        ans=0
        for right in range(n):
            map[fruits[right]]=map.get(fruits[right],0)+1
            while len(map)>2:
                map[fruits[left]]-=1
                if map[fruits[left]]==0:
                    del map[fruits[left]]
                left+=1
            ans=max(ans,right-left+1)
        return ans

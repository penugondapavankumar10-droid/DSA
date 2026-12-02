class Solution:
    def trap(self, height: list[int]) -> int:
        n=len(height)
        left=0
        right=n-1
        leftmax=height[left]
        rightmax=height[right]
        total=0
        while left<right:
            if leftmax < rightmax:
                left+=1
                leftmax=max(leftmax,height[left])
                total+=leftmax-height[left]
            else:
                right-=1
                rightmax=max(rightmax,height[right])
                total+=rightmax-height[right]
        return total

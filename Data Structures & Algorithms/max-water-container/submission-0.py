class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        left,right = 0,len(heights)-1
        best=0

        for i in range(len(heights)):

            width = right-left
            best= max(best,width*min(heights[left],heights[right]))

            if heights[left]<heights[right]:
                left+=1
            else:
                right-=1
        
        return best
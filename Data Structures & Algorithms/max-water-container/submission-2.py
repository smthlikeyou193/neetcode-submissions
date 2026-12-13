class Solution:
    def maxArea(self, heights: List[int]) -> int:
        best, left, right = 0, 0, len(heights)-1
        while left < right:
            length = right-left
            width = min(heights[left], heights[right])
            area = length * width
            best = max (area, best)
            if heights[left] < heights[right]:
                left+=1
            else:
                right-=1
        return best
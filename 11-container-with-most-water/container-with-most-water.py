class Solution:
    def maxArea(self, height: list[int]) -> int:
        left = 0
        right = len(height)-1
        max_area = 0

        while left < right:
            width = right-left
            h = min(height[left],height[right])

            area = h*width
            max_area = max(max_area,area)

            if height[left] < height[right]:
                left = left+1
            else:
                right = right-1
        return max_area
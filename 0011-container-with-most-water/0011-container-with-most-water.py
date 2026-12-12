class Solution:
    def maxArea(self, height):
        left = 0
        right = len(height) - 1
        max_area = 0

        while left < right:
            m_height = min(height[left], height[right])
            width = right - left 
            area = m_height * width 

            max_area = max(area, max_area)

            if height[left] < height[right]:
                left += 1

            else:
                right -=1

        return max_area
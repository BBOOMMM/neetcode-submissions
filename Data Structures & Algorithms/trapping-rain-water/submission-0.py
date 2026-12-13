class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        left_height_max = height[0]
        right_height_max = height[n-1]
        l, r = 1, n-1
        count = 0
        while l <= r:
            if left_height_max <= right_height_max:
                count += max(left_height_max - height[l], 0)
                left_height_max = max(left_height_max, height[l])
                l += 1
            else:
                count += max(right_height_max - height[r], 0)
                right_height_max = max(right_height_max, height[r])
                r -= 1
        return count

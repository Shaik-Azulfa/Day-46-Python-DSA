def addBinary(s1, s2): 
    return bin(int(s1, 2) + int(s2, 2))[2:]
class Solution:
    def maxWater(self, arr):
        # Two pointer approach O(n)
        left, right = 0, len(arr) - 1
        max_area = 0

        while left < right:
            # Area = width * min(height)
            width = right - left
            height = min(arr[left], arr[right])
            max_area = max(max_area, width * height)

            # Move the pointer with smaller height
            if arr[left] < arr[right]:
                left += 1
            else:
                right -= 1

        return max_area

# Example usage:
# arr = [1, 8, 6, 2, 5, 4, 8, 3, 7]
# print(Solution().maxWater(arr)) # Output: 49

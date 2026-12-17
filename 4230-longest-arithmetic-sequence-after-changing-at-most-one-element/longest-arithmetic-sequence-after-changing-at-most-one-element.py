class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n
        
        left = [2] * n
        left[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
                
        right = [2] * n
        right[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
                
        ans = max(left)
        
        for i in range(n):
            # Case 1: Extend left subarray by replacing nums[i]
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            # Case 2: Extend right subarray by replacing nums[i]
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            # Case 3: Bridge left and right subarrays by replacing nums[i]
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    l_len = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                    r_len = right[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                    ans = max(ans, l_len + 1 + r_len)
                    
        return ans
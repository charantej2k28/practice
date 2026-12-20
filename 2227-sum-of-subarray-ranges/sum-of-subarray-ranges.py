class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)

        def sum_subarray_max() -> int:
            total = 0
            stack = []  # Monotonically decreasing stack of indices
            for i in range(n + 1):
                # Sentinel at i == n forces remaining elements to pop
                while stack and (i == n or nums[stack[-1]] < nums[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        def sum_subarray_min() -> int:
            total = 0
            stack = []  # Monotonically increasing stack of indices
            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] > nums[i]):
                    mid = stack.pop()
                    left = stack[-1] if stack else -1
                    right = i
                    total += nums[mid] * (mid - left) * (right - mid)
                stack.append(i)
            return total

        return sum_subarray_max() - sum_subarray_min()
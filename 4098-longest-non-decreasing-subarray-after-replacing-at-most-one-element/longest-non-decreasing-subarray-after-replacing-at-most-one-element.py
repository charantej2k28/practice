from typing import List


class Solution:

  def longestSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    if n <= 2:
      return n

    left = [1] * n
    for i in range(1, n):
      if nums[i] >= nums[i - 1]:
        left[i] = left[i - 1] + 1

    right = [1] * n
    for i in range(n - 2, -1, -1):
      if nums[i] <= nums[i + 1]:
        right[i] = right[i + 1] + 1

    # Baseline answer (no replacement needed, or extending at boundaries)
    ans = max(max(left), 1 + right[1], left[n - 2] + 1)

    for i in range(1, n - 1):
      if nums[i - 1] <= nums[i + 1]:
        # Bridge left and right subarrays
        ans = max(ans, left[i - 1] + 1 + right[i + 1])
      else:
        # Extend either the left subarray or the right subarray
        ans = max(ans, left[i - 1] + 1, 1 + right[i + 1])

    return ans
from typing import List


class Solution:

  def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
    prereq = [0] * n
    for u, v in edges:
      prereq[v] |= 1 << u

    total_masks = 1 << n
    dp = [-1] * total_masks
    dp[0] = 0

    for mask in range(total_masks):
      if dp[mask] == -1:
        continue

      pos = mask.bit_count() + 1
      cur = dp[mask]

      for i in range(n):
        bit = 1 << i
        if not (mask & bit) and (mask & prereq[i]) == prereq[i]:
          next_mask = mask | bit
          val = cur + pos * score[i]
          if val > dp[next_mask]:
            dp[next_mask] = val

    return dp[total_masks - 1]
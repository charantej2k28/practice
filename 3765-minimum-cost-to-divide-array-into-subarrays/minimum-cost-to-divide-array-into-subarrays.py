class Solution:
    def minimumCost(self, nums: list[int], cost: list[int], k: int) -> int:
        n = len(nums)
        
        # 1-indexed prefix sums
        pref_nums = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_nums[i + 1] = pref_nums[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for i in range(1, n + 1):
            for j in range(i):
                subarray_cost = pref_nums[i] * (pref_cost[i] - pref_cost[j])
                k_penalty = k * (total_cost - pref_cost[j])
                dp[i] = min(dp[i], dp[j] + subarray_cost + k_penalty)
                
        return dp[n]
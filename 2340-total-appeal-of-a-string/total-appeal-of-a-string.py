class Solution:
    def appealSum(self, s: str) -> int:
        last_seen = {}
        n = len(s)
        total = 0

        for i, ch in enumerate(s):
            prev = last_seen.get(ch, -1)
            total += (i - prev) * (n - i)
            last_seen[ch] = i

        return total
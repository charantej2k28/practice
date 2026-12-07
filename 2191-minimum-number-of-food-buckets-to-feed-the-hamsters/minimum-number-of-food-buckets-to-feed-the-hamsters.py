class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        s = list(hamsters)
        n = len(s)
        buckets = 0
        
        for i in range(n):
            if s[i] == 'H':
                # 1. Already fed by a bucket on its left
                if i > 0 and s[i - 1] == 'B':
                    continue
                
                # 2. Greedily place a bucket on its right if possible
                if i + 1 < n and s[i + 1] == '.':
                    s[i + 1] = 'B'
                    buckets += 1
                # 3. Otherwise, place a bucket on its left if possible
                elif i > 0 and s[i - 1] == '.':
                    s[i - 1] = 'B'
                    buckets += 1
                # 4. Trapped with no adjacent empty spaces
                else:
                    return -1
                    
        return buckets
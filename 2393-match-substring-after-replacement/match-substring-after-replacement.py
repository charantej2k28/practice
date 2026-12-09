class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        n, m = len(s), len(sub)
        
        # Store allowed single-step replacements in a 128x128 ASCII table
        can_replace = [[False] * 128 for _ in range(128)]
        for old_char, new_char in mappings:
            can_replace[ord(old_char)][ord(new_char)] = True
            
        # Check every possible starting index in s
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                s_char = s[i + j]
                sub_char = sub[j]
                if s_char != sub_char and not can_replace[ord(sub_char)][ord(s_char)]:
                    match = False
                    break
            if match:
                return True
                
        return False
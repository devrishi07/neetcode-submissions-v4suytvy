from collections import Counter, defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        have = 0
        t_counts = Counter(t)
        res = (-1, -1)
        shortest = float('inf')
        curr = defaultdict(int)
        needed = len(t_counts)
        l = 0
    
        for r in range(len(s)):
            curr[s[r]] += 1

            if s[r] in t_counts and curr[s[r]] == t_counts[s[r]]:
                have += 1
            
            while have == needed:
                if r - l + 1 < shortest:    
                    res = (l, r)
                    shortest = r - l + 1
                curr[s[l]] -= 1
                if s[l] in t_counts and curr[s[l]] <  t_counts[s[l]]:
                    have -= 1
                l += 1
            
        if shortest == float('inf'): return ""

        l, r = res
        return s[l:r+1
        ]
            
                
                
                

            






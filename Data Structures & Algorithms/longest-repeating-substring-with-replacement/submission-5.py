from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        counts = defaultdict(int)
        longest = 0
        maxf = 0

        for r in range(len(s)):
            counts[s[r]] += 1
            maxf = max(counts[s[r]], maxf)
            
            while (r - l + 1) - maxf > k:
                counts[s[l]] -= 1
                l += 1
            
            longest = max(r - l + 1, longest)
        
        return longest
            

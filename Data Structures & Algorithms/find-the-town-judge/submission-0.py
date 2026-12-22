class Solution:
    def findJudge(self, n: int, trust: List[List[int]]) -> int:
        incoming = {}
        out = {}

        for a, b in trust:
            out[a] = 1 + incoming.get(a, 0)
            incoming[b] = 1 + incoming.get(b, 0)

        for i in range(1, n + 1):
            if i not in out and incoming.get(i, 0) == n - 1:
                return i
        
        return -1
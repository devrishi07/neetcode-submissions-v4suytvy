class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        n, m = len(image), len(image[0])
        old = image[sr][sc]
        if old == color: return image

        def dfs(i, j):
            if 0 <= i < n and 0 <= j < m and image[i][j] == old:
                image[i][j] = color

                dfs(i - 1, j)
                dfs(i + 1, j)
                dfs(i, j + 1)
                dfs(i, j - 1)
        
        dfs(sr, sc)
        return image


class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        
        res = 0
        directions = ((0, 1), (0, -1), (1, 0), (-1, 0))
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]:
                    for a, b in directions:
                        r, c = i + a, j + b
                        if r < 0 or r >= len(grid) or c < 0 or c >= len(grid[0]):
                            res += 1 
                            continue

                        res += 1 if grid[r][c] == 0 else 0

    
        return res
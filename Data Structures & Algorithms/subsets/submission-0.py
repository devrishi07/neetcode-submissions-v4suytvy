class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)

        def dfs(path, idx):
            res.append(path.copy())

            for i in range(idx, n):
                dfs(path + [nums[i]], i + 1)
            
        
        dfs([], 0)
        return res

        


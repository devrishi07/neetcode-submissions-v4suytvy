class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        n = len(nums)

        def dfs(path, total, idx):
            if total == target:
                res.append(path.copy())
                return
        
            for i in range(idx, n):
                if target - (total + nums[i]) >= 0:
                    dfs(path + [nums[i]], total + nums[i], i)
            
        
        dfs([], 0, 0)
        return res
                
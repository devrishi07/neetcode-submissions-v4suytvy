class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:
        n = len(nums)
        l, r = 0, n - 1
        

        while l <= r:
            m = (l + r) // 2

            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                if m > 0 and nums[m] == nums[m - 1]:
                    r = m - 1
                else:
                    break
        else:
            return [-1, -1]
        
        i = m 
        if m >= n - 1 or nums[m] != nums[m + 1]:
            return [i, i]

        l, r = m + 1, n - 1

        while l <= r:
            
            m = (l + r) // 2

            if nums[m] > target:
                r = m - 1
            elif nums[m] < target:
                l = m + 1
            else:
                if m < n - 1 and nums[m] == nums[m + 1]:
                    l = m + 1
                else:
                    break
        
        j = m

        return [i, j]


            

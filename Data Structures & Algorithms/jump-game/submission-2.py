class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [-1] * n

        def dfs(i):
            if i >= n - 1:
                return i == n - 1  
            
            if nums[i] == 0:
                return False
            
            if dp[i] != -1:
                return dp[i]

            res = False
            for j in range(nums[i], 0, -1):
                if dfs(i + j):
                    res = True
                    break
            
            dp[i] = res
            return res
        
        return dfs(0)
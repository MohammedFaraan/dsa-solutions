class Solution:
    def canJump(self, nums: List[int]) -> bool:
        n = len(nums)
        dp = [-1] * n

        def dfs(i):
            if i >= n - 1:
                return True
            
            if nums[i] == 0:
                return False
            
            if dp[i] != -1:
                return bool(dp[i])

            for j in range(nums[i], 0, -1):
                if dfs(i + j):
                    dp[i] = 1
                    return True
            
            dp[i] = 0
            return False
        
        return dfs(0)
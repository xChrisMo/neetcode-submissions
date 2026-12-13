class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        n = len(nums)

        total = sum(nums)
        if total % 2 == 1: return False

        target = total // 2

        memo = {}
        def dfs(i, running_sum):
            if (i, running_sum) in memo:
                return memo[(i, running_sum)]
                
            if i == n or running_sum > target:
                memo[(i, running_sum)] = False
                return memo[(i, running_sum)]

            if running_sum == target:
                memo[(i, running_sum)] = True
                return memo[(i, running_sum)]

            memo[(i, running_sum)] = dfs(i + 1, running_sum) or dfs(i + 1, running_sum + nums[i])
            return memo[(i, running_sum)]
            
        return dfs(0, 0)
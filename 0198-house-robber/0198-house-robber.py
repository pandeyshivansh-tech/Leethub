class Solution:
    def rob(self, nums: list[int]) -> int:
        dp = [-1]*(len(nums)+1)
        def f(i):
            if i==0:
                return nums[0]
            if i==1:
                return max(nums[0], nums[1])
            if dp[i]!=-1:
                return dp[i]
            take = f(i-2)+nums[i]
            skip = f(i-1)
            dp[i] = max(take, skip)
            return dp[i]
        return f(len(nums)-1)
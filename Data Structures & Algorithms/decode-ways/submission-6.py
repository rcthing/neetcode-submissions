class Solution:
    def numDecodings(self, s: str) -> int:
        if s[0] == "0":
            return 0
        dp = [0] * len(s)
        dp[0] = dp[-1] = 1
        for i in range(1, len(s)):
            if s[i] == "0" and (int(s[i-1]) > 2 or int(s[i-1]) < 1):
                return 0
            if s[i] == "0" and int(s[i-1]) < 3:
                dp[i] = dp[i-2]
                continue
            if 10 <= int(s[i-1: i+1]) <= 26:
                dp[i] = dp[i-1] + dp[i-2]
            else:
                dp[i] = dp[i-1]
            print(dp)

        return dp[len(s) - 1]

                
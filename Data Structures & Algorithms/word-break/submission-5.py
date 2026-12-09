class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True

        for i in range(len(s) - 1, -1, -1):
            print(dp)
            for w in wordDict:
                if s[i] == w[0] and i + len(w) <= len(s) and dp[i + len(w)] == True and s[i:i+len(w)] == w:
                    dp[i] = True

        return dp[0] == True
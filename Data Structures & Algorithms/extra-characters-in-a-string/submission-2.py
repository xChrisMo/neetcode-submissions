class Solution:
    def minExtraChar(self, s: str, dictionary: List[str]) -> int:
        wordSet = set(dictionary)
        memo = {}

        def dfs(i):
            # try see the max between max_val - i
            # 
            if i in memo:
                return memo[i]

            if i == len(s):
                memo[i] = 0
                return memo[i]
            # not good, cant set a terminal state

            best = 1 + dfs(i + 1)
            for word in wordSet:
                j = len(word)
                if s[i:i + j] == word:
                    best = min(best, dfs(i + j))

            memo[i] = best
            return memo[i]

        return dfs(0)
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # so it is 1dp
        # all words in wordDict are unique

        # so we have to dry dfs but add the count of words in wordDict ?

        n = len(s)
        wordSet = set(wordDict)
        memo = {}

        def dfs(i):
            if i in memo:
                return memo[i]

            if i == n:
                memo[i] = True
                return memo[i]

            for word in wordSet:
                j = len(word)
                if s[i:i + j] == word:
                    # if true, recurse in child
                    if dfs(i + j):
                        memo[i] = True
                        return memo[i]

            memo[i] = False
            return memo[i]

        return dfs(0)
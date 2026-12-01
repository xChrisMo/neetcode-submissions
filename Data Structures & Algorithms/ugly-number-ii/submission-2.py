class Solution:
    def nthUglyNumber(self, n: int) -> int:
        # moving on from Ugly Number 1, this computes the ugly number continually, up to 1690
        # so bruteforce would be the calculate ugly number from 1 to 1690, store in the list and simply return list[n]

        # use dynamic programmming simply because any example relies on subproblems. 
        # memo = {1:1}

        # def dp(i):
        #     # if i is in our memo, return it
        #     # if i not in memo, return its pre-computation
        #     if i in memo:
        #         return memo[i]

        #     # copying so we dont lose it
        #     n = i
        #     factors = [2,3,5]

        #     for fac in factors:
        #         while n % fac == 0:
        #             n //= fac

        #     if n == 1:
        #         # store as last element using size of the memo
        #         memo[len(memo) + 1] = i
            
        # # call dfs
        # return dp(n)

        number_list = [1]
        
        p2 = 0
        p3 = 0
        p5 = 0

        while len(number_list) < n:
            v2 = number_list[p2] * 2
            v3 = number_list[p3] * 3
            v5 = number_list[p5] * 5

            min_val = min(v2, v3, v5)
            number_list.append(min_val)

            if v2 == min_val:
                p2 += 1

            if v3 == min_val:
                p3 += 1

            if v5 == min_val:
                p5 += 1

        
        return number_list[-1]
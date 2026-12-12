class Solution:
    def candy(self, ratings: List[int]) -> int:
        # n children in line 
        # ratings is an array 

        # [1, 1, 1]
        # [1, 2, 1]

        # so if 

        n = len(ratings)
        arr = [1] * n

        # do a forward scan to check if you can increment in one scan
        # do a backward scan to make sure it is all goood

        for i in range(1, n):
            if ratings[i] > ratings[i - 1]:
                arr[i] = arr[i - 1] + 1

            
        for i in range(n - 2, -1, -1):
            if ratings[i] > ratings[i + 1]:
                arr[i] = max(arr[i], arr[i + 1] + 1)

        return sum(arr)
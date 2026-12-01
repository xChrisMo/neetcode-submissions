class Solution:
    def isUgly(self, n: int) -> bool:
        # ONLY divisbile by 2, 3 and 5

        # # so i make a copy of the number
        # k = n

        # # i want to try use a loop frpm 1 to halfway and see if it divides
        # if n == 1: return True

        # unique = set({2, 3, 5})

        # for i in range(1, (k // 2) + 1):
        #     if (k % i == 0) and (i not in unique):
        #         return False

        # return True


        # check for <= 0 as the constraints are so small and so great
        # so basically, if possible, keep breaking down by 2, 3, 5
        # simply check if or if not it equals to 1

            
        if n <= 0: return False

        while n % 2 == 0:
            n //= 2

        while n % 3 == 0:
            n //= 3

        while n % 5 == 0:
            n //= 5

        return n == 1
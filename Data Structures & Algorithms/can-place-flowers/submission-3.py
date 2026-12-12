class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        # 0 -> empty
        # 1 -> not empty

        # if n new flowers can be planted, return True
        # return False other wise

        # if left most == 0 and left_most + 1 < n and is 0, n -= 1
        # if right_most == 0 and right_most - 1 == 0, n -= 1
        # else, simply check left and right of each position
        s = len(flowerbed)

        for i in range(len(flowerbed)):
            left_pos = flowerbed[i - 1] if i > 0 else flowerbed[0]
            right_pos = flowerbed[i + 1] if (i + 1) < s else flowerbed[s - 1]

            if left_pos == 0 and right_pos == 0 and flowerbed[i] == 0:
                if n == 0: 
                    return True

                flowerbed[i] = 1
                n -= 1
            print(n)

        return n == 0
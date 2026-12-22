class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = 1
        out = []

        for i in range(len(digits) - 1, -1, -1):
            num = digits[i]

            if carry > 0:
                if num + 1 > 9:
                    num = 0

                else:
                    num += 1
                    carry -= 1
                    
            out.append(num)

        if carry == 1:
            out.append(1)
            carry = 0
        
        out = out[::-1]
        return out
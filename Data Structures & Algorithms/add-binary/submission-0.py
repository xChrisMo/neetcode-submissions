class Solution:
    def addBinary(self, a: str, b: str) -> str:
        carry = 0
        len_a = len(a) - 1
        len_b = len(b) - 1

        ans = []

        while len_a >= 0 or len_b >= 0 or carry != 0:
            val_a = int(a[len_a]) if len_a >= 0 else 0
            val_b = int(b[len_b]) if len_b >= 0 else 0

            val = carry + val_a + val_b

            carry = val // 2
            val %= 2
            len_a -= 1
            len_b -= 1
            
            ans.append(str(val))

        ans = ans[::-1]

        return ''.join((ans))
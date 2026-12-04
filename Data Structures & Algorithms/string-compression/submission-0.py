class Solution:
    def compress(self, chars: List[str]) -> int:
        # s = ''
        # if 1, append char
        # else, append char + group's length
        # if count > 1dp, store in bits....
        
        # my way

        # arr = []
        # from the 1-index, check if previpous issame as current, if it is the same, move forward
        # so the above line should use a while loop. so we should have like a counter of when it isnt the same
        # let us use a k
        # if not the same, store the character in arr

        # for each index, k == 1, while this == left, k += 1
        # else, if k > 1, arr .append k broken down, into single elemenet strings

        # return count array

        n = len(chars)
        write = 0
        i = 0

        while i < n:
            j = i

            while j < n and chars[j] == chars[i]:
                j += 1

            chars[write] = chars[i]
            write += 1

            if j - i > 1:
                for num in str(j - i):
                    chars[write] = num
                    write += 1

            i = j

        return write
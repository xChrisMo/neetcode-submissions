from collections import deque

class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        # use 2 queues and 1 index
        # pos_q = deque()
        # neg_q = deque()

        # for char in nums:
        #     if char < 0:
        #         neg_q.append(char)

        #     else:
        #         pos_q.append(char)

        # out = []
        
        # while pos_q or neg_q:
        #     out.append(pos_q.popleft())
        #     out.append(neg_q.popleft())

        # return out


        # nuu approach
        # set an array of [0]s
        # start positives on a 0 index, negs on a 1, increasing by 2 each time
        # add everytime

        n = len(nums)

        out = [0] * n
        pos_i = 0
        neg_i = 1

        for char in nums:
            if char < 0:
                out[neg_i] = char
                neg_i += 2

            else:
                out[pos_i] = char
                pos_i += 2

        return out
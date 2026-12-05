from collections import deque

class Solution:
    def rearrangeArray(self, nums: List[int]) -> List[int]:
        # use 2 queues and 1 index
        pos_q = deque()
        neg_q = deque()

        for char in nums:
            if char < 0:
                neg_q.append(char)

            else:
                pos_q.append(char)

        out = []
        
        while pos_q or neg_q:
            out.append(pos_q.popleft())
            out.append(neg_q.popleft())

        return out
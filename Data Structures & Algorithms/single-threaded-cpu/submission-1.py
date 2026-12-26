from heapq import heappop, heappush

class Solution:
    def getOrder(self, tasks: List[List[int]]) -> List[int]:
        # 0 indexed
        # enqueue, processing

        # [[[0,5,2],[1,4,4],[2,4,1],[3,2,1],[4,3,3]]]
        # normally cpu chooses shortest processing time 
        # if tied on processing, chooses smallest index

        # give an index to each 

        # sort by processing time

        # [[3,2,1],[4,3,3],[2,4,1],[0,5,2],[1,4,4]]

        # have a start time of 0, start counting from it
        # if enqueue time == time, pop, add index to list, add i = 3
        # while time > enqueue time, pop, add i == 4
        # 


        # with hints

        # set a time variable, starting from 0
        # iterate through i, add the i to the task
        # sort by enqueue time
        # minHeap (processingTime, index)
        # if not min_heap and curr_time < next_task_enqueue_time
        # 

        time = 0

        n = len(tasks)

        for i in range(n):
            tasks[i] = [i] + tasks[i]

        # print(tasks)
        tasks.sort(key=lambda x:x[1])
        # print(tasks)

        out = []
        min_heap = []
        
        # index, enqueuetime, processingtime
        i = 0

        while i < n or min_heap:
            # if not heap
            # jump time to next tasks enqueue time
            if not min_heap:
                time = max(time, tasks[i][1])

            # while time >= enqueutime, 
            while i < n and time >= tasks[i][1]:
                # add to heao
                heappush(min_heap, (tasks[i][2], tasks[i][0]))
                i += 1

            if min_heap:
                # pop task, append its index to out 
                pro_time, index = heappop(min_heap)
                out.append(index)
                # advance the time by the poppoed processing time
                time += pro_time


        return out
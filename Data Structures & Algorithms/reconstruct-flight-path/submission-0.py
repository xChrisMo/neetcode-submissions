class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # from_i, to_i
        # JFK is the start 

        # make adjacency list
        # write the Hierzollar algorithm
        # return the reverse of course..

        adj_list = defaultdict(list)

        for start, dst in tickets:
            adj_list[start].append(dst)

        for start in adj_list:
            adj_list[start].sort(reverse=True)

        print(adj_list)
        out = []

        def dfs(node):
            while adj_list[node]:
                nei = adj_list[node].pop()
                dfs(nei)

            out.append(node)

        dfs('JFK')
        return out[::-1]
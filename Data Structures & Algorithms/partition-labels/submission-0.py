class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        start_end = dict()

        for i, c in enumerate(s):
            if c in start_end:
                start_end[c][1] = i
            else:
                start_end[c] = [i, i]
        
        minH = []
        for c, val in start_end.items():
            heapq.heappush(minH, (val[0], val[1], c))
        
        groups = []
        while minH:
            g = []
            start, end, c1 = heapq.heappop(minH)

            g.append(c1)

            while minH and minH[0][0] < end:
                s, e, c2 = heapq.heappop(minH)
                g.append(c2)
                if end < e:
                    end = e
        
            groups.append(g)

        res = []
        for g in groups:
            starts = set()
            ends = set()
            for c in g:
                starts.add(start_end[c][0])
                ends.add(start_end[c][1])
            
            res.append(max(ends) - min(starts) + 1)

        return res
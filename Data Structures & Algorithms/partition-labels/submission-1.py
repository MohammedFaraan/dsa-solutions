class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        start_end = {}

        for i, c in enumerate(s):
            if c in start_end:
                start_end[c][1] = i
            else:
                start_end[c] = [i, i]

        intervals = sorted(start_end.values())

        res = []
        start, end = intervals[0]

        for curr_start, curr_end in intervals[1:]:
            if curr_start <= end:
                end = max(end, curr_end)
            else:
                res.append(end - start + 1)
                start, end = curr_start, curr_end

        res.append(end - start + 1)

        return res
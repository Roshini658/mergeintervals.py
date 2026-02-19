def merge(intervals):
    intervals.sort()
    res = []
    for interval in intervals:
        if res == []:
            res.append(interval)
        else:
            last = res[len(res) - 1]
            if interval[0] <= last[1]:
                if interval[1] > last[1]:
                    last[1] = interval[1]
            else:
                res.append(interval)
    return res


intervals = [[1,3],[2,6],[8,9],[9,11],[8,10],[2,4],[15,18],[16,17]]
print(merge(intervals))

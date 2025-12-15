def max_intervals(intervals):
    intervals.sort(key=lambda x: x[1])
    count = 0
    last_end = float('-inf')
    for start, end in intervals:
        if start >= last_end:
            count += 1
            last_end = end
    return count
intervals = [(1, 3), (2, 4), (3, 5), (0, 6), (5, 7)]
print(max_intervals(intervals))
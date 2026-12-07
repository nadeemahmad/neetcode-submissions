"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        start_times = sorted([interval.start for interval in intervals])
        end_times = sorted([interval.end for interval in intervals])

        count = 0
        start = 0
        end = 0

        result = 0
        while start < len(start_times) and end < len(end_times):
            if start_times[start] < end_times[end]:
                start += 1
                count += 1
            else:
                end += 1
                count -= 1
            
            result = max(result, count)

        return result




"""

(0, 40)
(5, 10) (15, 20) (20, 35)
7, 9
3, 8


intervals = [[0, 40], [5, 10], [15, 20]]

(0, 3, 5, 7, 15, 20)
(8, 9, 10, 20, 35, 40)

first_start_time = 0
first_end_time = 8



Get min off end times
if start time is less than min of end times, add to output
else update min time end 

loop through the intervals:
track the max of the start times
track the min of the end times

for each entry:
    if start is >= min of end times:
        ouput += 1
    else:



# Expected: 2
# Room A: [0, 40]
# Room B: [5, 10], then [15, 20]

intervals = [[1, 8], [8, 12]]
# Expected: 1

intervals = []
# Expected: 0
"""

        
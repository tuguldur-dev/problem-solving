"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        starts = sorted([interval.start for interval in intervals])
        ends = sorted([interval.end for interval in intervals])

        s = 0
        e = 0
        meetings = 0
        maxMeetings = 0
        while s < len(starts):
            if starts[s] < ends[e]:
                meetings += 1
                maxMeetings = max(maxMeetings, meetings)
                s+=1
            else:
                meetings -=1
                e+=1
        return maxMeetings


        
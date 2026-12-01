"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        maxMeeting = 0
        starts = sorted([interval.start for interval in intervals])
        ends = sorted([interval.end for interval in intervals])

        s = 0
        e = 0
        meeting = 0
        maxMeeting = 0
        while s < len(starts):
            if starts[s] < ends[e]:
                meeting += 1
                maxMeeting = max(meeting, maxMeeting)
                s += 1
            else:
                meeting -= 1
                e += 1
        return maxMeeting




        
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # We can first sort the intervals by their start times
        # This way we only really need to compare our current interval with the previous one!
        intervals.sort()

        res = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:
            # If our current interval starts at or after the previous one ends,
            # then there is no overlap and we can safely keep both intervals
            if start >= prevEnd:
                prevEnd = end
            
            else:
                # At this point we know that both intervals overlap, so we have to get rid of one of them
                res += 1

                # But now we have to answer... which one do we get rid of?
                # If you think about it, we are better off keeping the interval that ends earlier
                # as this gives the subsequent intervals more room to exist without overlapping
                
                # eg if we have [1, 5] and [2, 3], we are better off keeping [2, 3]
                # since keeping [1, 5] could cause more overlaps down the line
                prevEnd = min(end, prevEnd)

        return res
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        sorted_intervals = sorted(intervals, key=lambda interval: interval[0])

        res = []

        start_prev = sorted_intervals[0][0]
        end_prev = sorted_intervals[0][1]

        print(start_prev, end_prev)

        for i in range(1, len(intervals)):
            start_curr = sorted_intervals[i][0]
            end_curr = sorted_intervals[i][1]
            if start_curr >= start_prev and end_curr <= end_prev:
                print("pass1")
                continue
            elif start_curr <= end_prev and end_curr >= end_prev:
                print("pass2")
                end_prev = end_curr
                print(start_prev, end_prev)
            else:
                print("pass3")
                res.append([start_prev, end_prev])
                start_prev = start_curr
                end_prev = end_curr
            
        
        res.append([start_prev, end_prev])
            
        return res
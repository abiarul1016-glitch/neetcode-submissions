class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        tracker = {}

        # add to tracker
        for num in nums:
            if num not in tracker:
                tracker[num] = 0

            tracker[num] += 1

        # sort tracker in order of frequency
        sorted_tracker = list(sorted(tracker.items(), key=lambda item: item[1], reverse=True))

        res = [item[0] for item in sorted_tracker[:k]]

        # return list of results
        return res
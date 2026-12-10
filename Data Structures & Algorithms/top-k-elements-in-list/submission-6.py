# one-pass hash map solution

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        tracker = {}

        # map numbers to frequency
        for num in nums:
            tracker[num] = tracker.get(num, 0) + 1

        # make hash array, ordering frequencies
        frequencies = [[] for _ in range(len(nums) + 1)]
        
        for num in tracker:
            frequencies[tracker.get(num)].append(num)

        # return the results with k elements
        results = []
        
        for index in range(len(frequencies) - 1, 0, -1):           
            for num in frequencies[index]:
                results.append(num)

                if len(results) == k:
                    return results


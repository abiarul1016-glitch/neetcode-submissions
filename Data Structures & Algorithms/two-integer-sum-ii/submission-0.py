class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        tracker = {}

        for index, num in enumerate(numbers):
            complement = target - num

            if complement in tracker:
                return [tracker[complement], index + 1]

            tracker[num] = index + 1
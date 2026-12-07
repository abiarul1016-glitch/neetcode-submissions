class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        count = {}

        # make dict mapping array items to count
        for num in nums:
            if num not in count:
                count[num] = 0
            
            count[num] += 1

        # check through dict to see if count > 1
        for num in count:
            if count[num] > 1:
                return True
        
        # return false if all counts = 1
        return False
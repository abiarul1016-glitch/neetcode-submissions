class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        results = [1 for _ in range(len(nums))]

        # 1st pass - insert prefix product
        prefix = 1
        for index, num in enumerate(nums):
            if index != 0:
                results[index] = prefix * results[index - 1]
            
            prefix = num

        # 2nd pass - multiply in postfix product
        postfix = 1
        for index in range(len(nums) - 1, -1, -1):
            if index != len(nums) - 1:
                results[index] *= postfix
            
            postfix *= nums[index]

        # return result
        return results
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        result = [1 for _ in range(len(nums))]

        # 1st pass - calculate prefixes
        prefix = 1
        for index in range(len(nums)):
            result[index] = prefix

            prefix *= nums[index]

        # 2nd pass - multiply in postfixes
        postfix = 1
        for index in range(len(nums) - 1, -1, -1):
            result[index] *= postfix

            postfix *= nums[index]

        # return result
        return result
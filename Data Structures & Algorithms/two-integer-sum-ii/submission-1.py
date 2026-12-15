# using two pointers,
# and adjusting sum

class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        
        lp = 0
        rp = len(numbers) - 1

        while lp < rp:
            curSum = numbers[lp] + numbers[rp]
            if curSum == target:
                return [lp + 1, rp + 1]
            elif curSum < target:
                lp += 1
            else:
                rp -= 1

        # no sol
        return []
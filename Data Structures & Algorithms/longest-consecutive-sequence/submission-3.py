# using sets, sorting, and streaks

class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        if nums == []:
            return 0

        else:
            sorted_nums = sorted(set(nums))

            tracker = {}

            count = 1
            key_num = sorted_nums[0]

            for index in range(len(sorted_nums) - 1):

                current_num = sorted_nums[index]
                next_num = sorted_nums[index + 1]

                if current_num + 1 == next_num:
                    count += 1
                else:
                    tracker[key_num] = count

                    key_num = next_num
                    count = 1

            # if there were no breaks in the streak
            tracker[key_num] = count
                
            return max(list(tracker.values()))
            
# two pointers and sliding window
# and using hash set for efficient lookup

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        lp = 0
        rp = 0

        sub = {}
        max_length = 0

        while rp < len(s):
            if (char := s[rp]) in sub:
                max_length = max(max_length, len(sub))

                keys = list(sub.keys())

                while char in sub:
                    sub.pop(keys[0])
                    lp += 1

                    keys.pop(0)

            sub[char] = 1
            
            rp += 1

        # for last case
        max_length = max(max_length, len(sub))
        
        return max_length
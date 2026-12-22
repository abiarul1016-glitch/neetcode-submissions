# sliding window using sets

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        lp = 0

        charSet = set()
        max_len = 0

        for rp in range(len(s)):
            if (char:=s[rp]) in charSet:

                max_len = max(max_len, len(charSet))

                while char in charSet:
                    # update window, remove first el, then update l pos
                    charSet.remove(s[lp])
                    lp += 1
            
            charSet.add(char)

        max_len = max(max_len, len(charSet))
        return max_len
# cleaner sol

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        lp = 0
        charSet = set()
        res = 0

        for rp in range(len(s)):
            if (char:= s[rp]) in charSet:

                while char in charSet:
                    charSet.remove(s[lp])
                    lp += 1

            charSet.add(char)
            res = max(res, len(charSet))

        return res
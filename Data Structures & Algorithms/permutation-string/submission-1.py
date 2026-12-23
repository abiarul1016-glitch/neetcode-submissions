class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # get window size and hash
        len_w = len(s1)
        freq_s1 = {}
        for char in s1:
            freq_s1[char] = freq_s1.get(char, 0) + 1

        # init window
        lp = 0
        rp = len_w - 1
        
        # go until hit end of s2
        while rp < len(s2):

            # create freq for current sub s range
            freq_sub = {}
            for char in s2[lp: rp + 1]:
                freq_sub[char] = freq_sub.get(char, 0) + 1

            # compare with hash_s:
            if freq_s1 == freq_sub:
                return True

            lp += 1
            rp += 1

        return False
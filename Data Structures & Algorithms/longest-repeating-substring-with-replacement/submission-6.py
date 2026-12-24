# sliding window + frequency + shared hash table

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # init window
        lp = 0

        # init shared hash table
        freq = {}

        res = 0

        # iter through all possible rps,
        for rp in range(len(s)):
            r_char = s[rp]
            freq[r_char] = freq.get(r_char, 0) + 1

            # while len of subs - most freq char > k:
                # increment lp and update table
            while (len_sub:=rp - lp + 1) - (max(list(freq.values()))) > k:
                l_char = s[lp]
                freq[l_char] -= 1
                lp += 1

            # add len to res
            res = max(res, len_sub)

        return res
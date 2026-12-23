# frequency + sliding window strategy

class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # init window
        lp = 0
        res = 0
        
        # init hash set
        freq = {}

        # extend r
        for rp in range(len(s)):
            
            # update freq
            char = s[rp]
            freq[char] = freq.get(char, 0) + 1
            
            # num_replace = len(sub_s) - max(freq)
            len_sub = rp - lp + 1
            most_often = max(list(freq.values()))
            num_replacements = len_sub - most_often

            # if num_rep <= k:
                # new longest
            if num_replacements <= k:
                res = max(res, len_sub)

            # else:
                # update lp until num_rep = k
            else:
                while len_sub - most_often != k:
                    
                    freq[s[lp]] -= 1
                    lp += 1

                    sub_s = s[lp: rp + 1]
                    len_sub = len(sub_s)
                    most_often = max(list(freq.values()))


            # do max again

        return res

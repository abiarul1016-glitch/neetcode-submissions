# sliding window + freq
# more optimal using hash array

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # init target hash
        target = [0 for _ in range(26)]
        for char in s1:
            target[ord(char) - ord('a')] += 1

        # init window
        lp = 0
        rp = len(s1) - 1

        tracker = [0 for _ in range(26)]
        # init first update to tracker
        for i in range(rp):
            tracker[ord(s2[i]) - ord('a')] += 1


        # iter through s2 and update tracker
        while rp < len(s2):
            tracker[ord(s2[rp]) - ord('a')] += 1

            if tracker == target:
                return True

            tracker[ord(s2[lp]) - ord('a')] -= 1
            lp += 1
            
            rp += 1

        return False

            
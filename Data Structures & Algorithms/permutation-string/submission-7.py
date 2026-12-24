# sliding window + freq
# more optimal using shared hash array

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        # init target hash
        target = [0 for _ in range(26)]
        for char in s1:
            target[ord(char) - ord('a')] += 1

        # init window
        lp = 0
        rp = len(s1) - 1

        # init tracker hash - and initial update
        tracker = [0 for _ in range(26)]
        for i in range(rp):
            tracker[ord(s2[i]) - ord('a')] += 1


        # iter through s2 and update tracker
        while rp < len(s2):
            tracker[ord(s2[rp]) - ord('a')] += 1

            if tracker == target:
                return True

            # move window along left, so decrement lp char
            tracker[ord(s2[lp]) - ord('a')] -= 1
            lp += 1
            
            # set up rp
            rp += 1

        return False

            
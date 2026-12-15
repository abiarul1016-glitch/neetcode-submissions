# two pointer strategy
# more efficient since it uses less memory and does not need to check the entire string - can stop halfway

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        clean_s = s.lower()

        l_p = 0
        r_p = len(clean_s) - 1

        while l_p < r_p:

            # move inward until alnum is reached
            while l_p < r_p and not clean_s[l_p].isalnum():
                l_p += 1
            
            while r_p > l_p and not clean_s[r_p].isalnum():
                r_p -= 1

            if clean_s[l_p] == clean_s[r_p]:
                l_p += 1
                r_p -=1
            else:
                return False

        return True
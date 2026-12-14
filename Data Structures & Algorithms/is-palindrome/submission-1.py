# comparing lists

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        # 1. lowercase 2. strip non-alnum 3. and join
        s = ''.join(filter(str.isalnum, [char for char in s.lower()]))

        L = [letter for letter in s]
        reversed_L = L[::-1]
        
        # compare lists
        return L == reversed_L
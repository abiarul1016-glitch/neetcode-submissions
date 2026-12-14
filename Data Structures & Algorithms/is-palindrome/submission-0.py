# comparing lists

class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = ''.join(filter(str.isalnum, [char for char in s.lower()]))

        L = [letter for letter in s]
        reversed_L = L[::-1]
        
        return L == reversed_L
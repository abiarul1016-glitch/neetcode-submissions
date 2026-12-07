class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        def countLetters(string: str) -> Dict:
            
            count = {}

            for letter in string:
                if letter not in count:
                    count[letter] = 0
                
                count[letter] += 1

            return count

        # map each letter to a count in dict
        s_count = countLetters(s)
        t_count = countLetters(t)

        # check if dicts are equal
        if s_count.keys() != t_count.keys():
            return False

        for letter in s_count:
            if s_count[letter] != t_count[letter]:
                return False
        
        return True
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # helper function to create keys from words
        def word_to_array(word):

            array = [0 for _ in range(26)]

            for letter in word:
                index = ord(letter) - ord('a')
                array[index] += 1

            return tuple(array)

        tracker = {}

        for word in strs:
            word_arr = word_to_array(word)

            if word_arr not in tracker:
                tracker[word_arr] = []

            tracker[word_arr].append(word)

        return list(tracker.values())
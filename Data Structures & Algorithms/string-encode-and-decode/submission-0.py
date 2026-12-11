# strategy arbitrary delimiter

class Solution:

    def encode(self, strs: List[str]) -> str:
        ciphertext = ''
        for string in strs:
            ciphertext += string + '{break}'

        return ciphertext

    def decode(self, s: str) -> List[str]:
        strs = s.split('{break}')
        strs.pop(-1)

        return strs

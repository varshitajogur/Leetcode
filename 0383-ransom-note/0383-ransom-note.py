
class Solution:
    def canConstruct(self, ransomNote, magazine):

        freq = [0] * 26

        # Count characters in magazine
        for ch in magazine:
            freq[ord(ch) - ord('a')] += 1

        # Check ransomNote characters
        for ch in ransomNote:
            index = ord(ch) - ord('a')

            if freq[index] == 0:
                return False

            freq[index] -= 1

        return True

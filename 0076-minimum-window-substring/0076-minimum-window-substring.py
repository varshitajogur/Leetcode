
class Solution:
    def minWindow(self, s, t):

        if not s or not t:
            return ""

        # Store frequency of characters in t
        char_map = {}

        for char in t:
            char_map[char] = char_map.get(char, 0) + 1

        left = 0
        required = len(char_map)
        formed = 0

        window_map = {}

        min_len = float("inf")
        start = 0

        for right in range(len(s)):

            char = s[right]

            # Add character to window
            window_map[char] = window_map.get(char, 0) + 1

            # Check if character frequency matches
            if char in char_map and window_map[char] == char_map[char]:
                formed += 1

            # Shrink window while all characters are matched
            while formed == required:

                # Update minimum window
                if right - left + 1 < min_len:
                    min_len = right - left + 1
                    start = left

                # Remove leftmost character
                left_char = s[left]
                window_map[left_char] -= 1

                if left_char in char_map and window_map[left_char] < char_map[left_char]:
                    formed -= 1

                left += 1

        if min_len == float("inf"):
            return ""

        return s[start:start + min_len]

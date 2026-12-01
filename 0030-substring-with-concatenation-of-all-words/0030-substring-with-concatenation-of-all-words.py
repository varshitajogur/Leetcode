
class Solution:
    def findSubstring(self, s, words):

        result = []

        if not s or not words:
            return result

        word_len = len(words[0])
        word_count = len(words)

        word_map = {}

        for word in words:
            word_map[word] = word_map.get(word, 0) + 1

        for i in range(word_len):

            left = i
            count = 0
            seen = {}

            for right in range(i, len(s) - word_len + 1, word_len):

                word = s[right:right + word_len]

                if word in word_map:

                    seen[word] = seen.get(word, 0) + 1
                    count += 1

                    while seen[word] > word_map[word]:

                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1

                        left += word_len
                        count -= 1

                    if count == word_count:

                        result.append(left)

                        left_word = s[left:left + word_len]
                        seen[left_word] -= 1

                        left += word_len
                        count -= 1

                else:
                    seen.clear()
                    count = 0
                    left = right + word_len

        return result

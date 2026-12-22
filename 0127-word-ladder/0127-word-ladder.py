
from collections import deque

class Solution:
    def ladderLength(self, beginWord, endWord, wordList):

        wordSet = set(wordList)

        if endWord not in wordSet:
            return 0

        queue = deque([(beginWord, 1)])
        visited = set([beginWord])

        while queue:
            word, count = queue.popleft()

            if word == endWord:
                return count

            for i in range(len(word)):
                for ch in 'abcdefghijklmnopqrstuvwxyz':

                    newWord = word[:i] + ch + word[i+1:]

                    if newWord in wordSet and newWord not in visited:
                        visited.add(newWord)
                        queue.append((newWord, count + 1))

        return 0

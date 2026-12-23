
class WordDictionary:

    def __init__(self):
        self.children = {}
        self.is_end = False

    def addWord(self, word):
        node = self

        for char in word:
            if char not in node.children:
                node.children[char] = WordDictionary()

            node = node.children[char]

        node.is_end = True

    def search(self, word):

        def dfs(index, node):

            if index == len(word):
                return node.is_end

            char = word[index]

            if char == '.':
                for child in node.children.values():
                    if dfs(index + 1, child):
                        return True

                return False

            if char not in node.children:
                return False

            return dfs(index + 1, node.children[char])

        return dfs(0, self)

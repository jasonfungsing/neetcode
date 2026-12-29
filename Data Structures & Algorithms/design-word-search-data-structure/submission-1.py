class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = True

    def search(self, word: str) -> bool:
        return self.helper(word, self.root)
    
    def helper(self, word: str, node:TrieNode) -> bool:
        cur = node
        for i, c in enumerate(word):
            if c != ".":
                if c not in cur.children:
                    return False
                cur = cur.children[c]
            else:
                for child in cur.children.values():
                    if self.helper(word[i+1:],child):
                        return True
                return False
        return cur.word  


# Your WordDictionary object will be instantiated and called as such:
# obj = WordDictionary()
# obj.addWord(word)
# param_2 = obj.search(word)
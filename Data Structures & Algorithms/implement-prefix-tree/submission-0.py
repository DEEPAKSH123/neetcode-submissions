class TrieNode:
    def __init__(self):
        self.endOfWord=False
        self.map={}

class PrefixTree:

    def __init__(self):
        self.root=TrieNode()
        

    def insert(self, word: str) -> None:
        cur=self.root
        for c in word:
            if c not in cur.map:
                node=TrieNode()
                cur.map[c]=node
            cur=cur.map[c]
        cur.endOfWord=True


    def search(self, word: str) -> bool:
        cur=self.root
        for c in word:
            if c not in cur.map:
                return False
            cur=cur.map[c]
        return cur.endOfWord
        

    def startsWith(self, prefix: str) -> bool:
        cur=self.root
        for c in prefix:
            if c not in cur.map:
                return False
            cur=cur.map[c]
        return True
        
        
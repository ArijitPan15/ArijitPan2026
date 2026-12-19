"""Store words and answer exact-word and prefix lookup queries."""

class Trie:
    def __init__(self):
        self.root={}
        self.end=object()
    def insert(self,word):
        node=self.root
        for char in word:
            node=node.setdefault(char,{})
        node[self.end]=True
    def _node(self,prefix):
        node=self.root
        for char in prefix:
            if char not in node:
                return None
            node=node[char]
        return node
    def contains(self,word):
        node=self._node(word)
        return node is not None and self.end in node
    def starts_with(self,prefix):
        return self._node(prefix) is not None


def test():
    assert (lambda trie: (trie.insert("python"),trie.contains("python"),trie.starts_with("py"),trie.contains("py")))(Trie())==(None,True,True,False)


if __name__ == "__main__":
    test()

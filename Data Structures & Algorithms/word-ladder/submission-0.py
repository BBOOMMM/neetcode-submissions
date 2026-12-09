class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        def near(s, t):
            if len(s)!=len(t):
                return False
            diff = 0
            for i in range(len(s)):
                if s[i]!=t[i]:
                    diff += 1
                if diff > 1:
                    return False
            return True
        
        wordList.append(beginWord)
        edges = defaultdict(list)
        for word1 in wordList:
            for word2 in wordList:
                if near(word1, word2):
                    edges[word1].append(word2)
        
        # print(edges)

        q = deque([beginWord])
        visited = set([beginWord])
        step = 1
        while q:
            q_len = len(q)
            for _ in range(q_len):
                node = q.popleft()
                # print(node)
                if node == endWord:
                    return step
                for near_node in edges[node]:
                    if near_node in visited:
                        continue
                    q.append(near_node)
                    visited.add(near_node)
            step += 1
        
        return 0

        
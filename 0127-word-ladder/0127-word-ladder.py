class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        s = set(wordList)
        q = deque()
        q.append((beginWord,1))
        s.discard(beginWord)
        while q:
            word, steps = q.popleft()
            # print(word,steps)

            if word == endWord:
                return steps

            for i in range(len(word)):
                chars = list(word)
                original = word[i]
                # print(original)
                for ch in range(ord('a'),ord('z')+1,1):
                    chars[i] = chr(ch)
                    w = ''.join(chars)
                    # print(w)
                    if w in s:
                        q.append((w,steps+1))
                        s.discard(w)
                chars[i] = original
                word = ''.join(chars)
        return 0

                

